import unittest

from model_bench import preflight as P

GIB = 1 << 30
TH = P.Thresholds(max_disk_util=0.3, ram_factor=1.15, max_load_per_cpu=0.5, max_foreign_gpu_mib=512, strict=True)


def calm(**over):
    r = {"disk_util": 0.02, "mem_available_bytes": 40 * GIB, "load1": 1.0, "cpus": 24,
         "gpu_processes": [], "gpu": {"name": "X", "vram_total_mib": 24000, "vram_used_mib": 500}}
    r.update(over)
    return r


FULL_GPU = {"name": "X", "vram_total_mib": 24000, "vram_used_mib": 24000}   # no room: the model lives in RAM


class Placement(unittest.TestCase):
    """RAM is checked for what will actually sit in RAM. A model that fits in free VRAM needs only
    headroom; one that does not needs the part that spills over. No factor is applied to memory the
    model never touches."""

    def test_a_model_that_fits_in_vram_needs_only_headroom(self):
        # 18 GiB x 1.15 = 20.7 GiB fits in 23 GiB free VRAM; 16 GiB of RAM is plenty
        self.assertEqual(P.decide(calm(mem_available_bytes=16 * GIB), TH, 18 * GIB), (True, []))

    def test_headroom_is_still_required(self):
        ok, why = P.decide(calm(mem_available_bytes=GIB), TH, 18 * GIB)
        self.assertFalse(ok)
        self.assertIn("RAM", why[0])

    def test_the_spill_must_fit_in_ram(self):
        # 30 GiB x 1.15 = 34.5 GiB; free VRAM 23500 MiB; spill ~11.6 GiB + headroom
        big = 30 * GIB
        self.assertFalse(P.decide(calm(mem_available_bytes=12 * GIB), TH, big)[0])
        self.assertTrue(P.decide(calm(mem_available_bytes=16 * GIB), TH, big)[0])

    def test_an_unmeasured_gpu_means_the_whole_model_is_checked_against_ram(self):
        r = calm(mem_available_bytes=16 * GIB)
        del r["gpu"]
        self.assertFalse(P.decide(r, TH, 18 * GIB)[0])


class Decide(unittest.TestCase):
    def test_calm_machine_is_ok(self):
        self.assertEqual(P.decide(calm(), TH, 18 * GIB), (True, []))

    def test_busy_model_disk_refuses_with_the_number(self):
        ok, why = P.decide(calm(disk_util=0.98), TH, 18 * GIB)
        self.assertFalse(ok)
        self.assertRegex(why[0], r"disk.*98%")

    def test_disk_at_the_threshold_is_allowed(self):
        self.assertTrue(P.decide(calm(disk_util=0.3), TH, GIB)[0])

    def test_not_enough_ram_for_the_model(self):
        ok, why = P.decide(calm(mem_available_bytes=18 * GIB, gpu=FULL_GPU), TH, 18 * GIB)
        self.assertFalse(ok)
        self.assertRegex(why[0], "RAM")

    def test_ram_exactly_model_times_factor_is_allowed(self):
        self.assertTrue(P.decide(calm(mem_available_bytes=int(10 * GIB * 1.15) + TH.ram_headroom_gib * GIB, gpu=FULL_GPU), TH, 10 * GIB)[0])

    def test_load_average_per_cpu(self):
        ok, why = P.decide(calm(load1=13.0), TH, GIB)
        self.assertFalse(ok)
        self.assertRegex(why[0], "load")

    def test_foreign_gpu_process_above_threshold(self):
        procs = [{"pid": 4242, "name": "/usr/bin/other", "mib": 2048}]
        ok, why = P.decide(calm(gpu_processes=procs), TH, GIB)
        self.assertFalse(ok)
        self.assertRegex(why[0], r"GPU.*4242.*2048")

    def test_small_foreign_gpu_process_is_tolerated(self):
        procs = [{"pid": 1, "name": "x", "mib": 100}]
        self.assertTrue(P.decide(calm(gpu_processes=procs), TH, GIB)[0])

    def test_every_reason_is_reported_not_just_the_first(self):
        ok, why = P.decide(calm(disk_util=0.9, load1=30.0), TH, GIB)
        self.assertEqual(len(why), 2)

    def test_unmeasured_reading_refuses_when_strict(self):
        r = calm()
        del r["disk_util"]
        ok, why = P.decide(r, TH, GIB)
        self.assertFalse(ok)
        self.assertRegex(why[0], "unmeasured.*disk")

    def test_unmeasured_reading_passes_when_not_strict(self):
        r = calm()
        del r["disk_util"]
        self.assertTrue(P.decide(r, P.Thresholds(**{**TH.__dict__, "strict": False}), GIB)[0])

    def test_unknown_model_size_is_unmeasured(self):
        ok, why = P.decide(calm(), TH, None)
        self.assertFalse(ok)
        self.assertRegex(why[0], "unmeasured.*model size")


class Parsers(unittest.TestCase):
    def test_meminfo(self):
        txt = "MemTotal:       65000000 kB\nMemAvailable:   20000000 kB\nSwapTotal: 16000000 kB\nSwapFree: 6000000 kB\n"
        self.assertEqual(P.parse_meminfo(txt), {"mem_available_bytes": 20000000 * 1024, "swap_used_bytes": 10000000 * 1024})

    def test_diskstats_io_ticks(self):
        line = "   8       2 sda2 100 0 800 50 200 0 1600 60 0 7777 120 0 0 0 0 0 0\n"
        self.assertEqual(P.parse_diskstats(line, "sda2"), 7777)
        self.assertIsNone(P.parse_diskstats(line, "sdb"))

    def test_disk_util_from_two_samples(self):
        self.assertAlmostEqual(P.util_from_ticks(1000, 1990, 1.0), 0.99)
        self.assertEqual(P.util_from_ticks(0, 5000, 1.0), 1.0)  # clamped, ticks can exceed wall by a hair

    def test_nvidia_compute_apps_csv(self):
        txt = "1234, /usr/bin/ollama, 17000\n99, python3, 300\n"
        self.assertEqual(P.parse_compute_apps(txt), [
            {"pid": 1234, "name": "/usr/bin/ollama", "mib": 17000}, {"pid": 99, "name": "python3", "mib": 300}])

    def test_nvidia_no_apps(self):
        self.assertEqual(P.parse_compute_apps(""), [])
        self.assertEqual(P.parse_compute_apps("No devices were found\n"), [])

    def test_gpu_query_csv(self):
        self.assertEqual(P.parse_gpu("NVIDIA GeForce RTX 4090, 595.99.02, 24564, 526\n"),
                         {"name": "NVIDIA GeForce RTX 4090", "driver": "595.99.02", "vram_total_mib": 24564, "vram_used_mib": 526})


class Foreign(unittest.TestCase):
    def test_own_pids_and_allowed_names_are_not_foreign(self):
        procs = [{"pid": 10, "name": "/bin/llama-server", "mib": 9000}, {"pid": 11, "name": "x", "mib": 800},
                 {"pid": 12, "name": "/usr/bin/ollama", "mib": 5000}]
        got = P.foreign(procs, own_pids={10}, allow_names=["ollama"])
        self.assertEqual([p["pid"] for p in got], [11])


class EnvShape(unittest.TestCase):
    def test_env_record_has_only_measured_keys(self):
        r = calm()
        del r["disk_util"]
        env = P.env_record(r, swap_used_bytes=0)
        self.assertNotIn("model_disk_util", env)
        self.assertEqual(env["swap_used_mib"], 0)
        self.assertEqual(env["vram_used_mib_before"], 500)
        self.assertEqual(env["gpu"], "X")


if __name__ == "__main__":
    unittest.main()


class WholeDisk(unittest.TestCase):
    """The model store's busy-ness is a property of the physical disk, not its partition. Found on
    the first real run: models on sda2 read at ~60 MB/s while Timeshift saturated sda1, yet the
    partition's own counters showed 0% and preflight passed. Every load then timed out."""

    def fake_sysfs(self, root):
        import os
        dev = os.path.join(root, "devices", "pci0", "block", "sda")
        os.makedirs(os.path.join(dev, "sda2"))
        open(os.path.join(dev, "sda2", "partition"), "w").write("2\n")
        os.makedirs(os.path.join(root, "dev", "block"))
        os.symlink(os.path.join(dev, "sda2"), os.path.join(root, "dev", "block", "8:2"))
        os.makedirs(os.path.join(root, "block"))
        return root

    def test_a_partition_resolves_to_its_whole_disk(self):
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(P.disk_of(8, 2, self.fake_sysfs(d)), "sda")

    def test_a_whole_disk_stays_itself(self):
        import os, tempfile
        with tempfile.TemporaryDirectory() as d:
            self.fake_sysfs(d)
            os.symlink(os.path.join(d, "devices", "pci0", "block", "sda"), os.path.join(d, "dev", "block", "8:0"))
            self.assertEqual(P.disk_of(8, 0, d), "sda")


class ReadSpeed(unittest.TestCase):
    """What matters is whether the model loads in time, so preflight measures the model disk's
    read speed and projects the load. %util misleads on an NVMe: on 2026-12-08 it read 88% busy
    while the same disk read 1.3 GB/s; on a saturated SATA disk it read 60 MB/s and every load
    timed out. The read speed tells both cases apart; util does not."""

    TH = P.Thresholds(max_disk_util=0.3, ram_factor=1.15, max_load_per_cpu=0.5, max_foreign_gpu_mib=512,
                      strict=True, max_load_s=120.0)

    def test_a_fast_disk_passes_even_when_util_is_high(self):
        r = calm(disk_util=0.88, read_mbps=1300.0)
        self.assertEqual(P.decide(r, self.TH, 17 * GIB), (True, []))

    def test_a_slow_disk_refuses_with_the_projected_load_time(self):
        ok, why = P.decide(calm(disk_util=0.05, read_mbps=60.0), self.TH, 17 * GIB)
        self.assertFalse(ok)
        self.assertIn("60 MB/s", why[0])
        self.assertIn("load", why[0])

    def test_without_a_read_measurement_util_still_decides(self):
        self.assertFalse(P.decide(calm(disk_util=0.9), self.TH, 17 * GIB)[0])

    def test_the_read_probe_measures_a_real_file(self):
        import os, tempfile
        with tempfile.TemporaryDirectory() as d:
            f = os.path.join(d, "blob")
            with open(f, "wb") as h:
                h.write(os.urandom(8 << 20))
            mbps, mib = P.read_speed(d, probe_mib=4)
            self.assertGreater(mbps, 0)
            self.assertEqual(mib, 4)


class OwnModelResident(unittest.TestCase):
    """Found on the first real run: between two tasks of one cell the bench's own model stayed
    loaded. Ollama's runner is /usr/local/lib/ollama/llama-server, whose basename does not say
    'ollama', so it counted as a foreign GPU process; and the RAM check charged the resident
    model's size against RAM again. The second task was refused by the bench's own model."""

    def test_the_runtimes_own_runner_is_matched_by_its_install_path(self):
        procs = [{"pid": 9, "name": "/usr/local/lib/ollama/llama-server", "mib": 21180}]
        self.assertEqual(P.foreign(procs, (), ["ollama"]), [])

    def test_a_standalone_llama_server_is_still_foreign_to_ollama(self):
        procs = [{"pid": 9, "name": "/opt/llama/bin/llama-server", "mib": 21180}]
        self.assertEqual(len(P.foreign(procs, (), ["ollama"])), 1)

    def test_a_resident_model_needs_only_headroom_in_ram(self):
        r = calm(mem_available_bytes=14 * GIB, gpu={"name": "X", "vram_total_mib": 24000, "vram_used_mib": 21300},
                 gpu_processes=[{"pid": 9, "name": "/usr/local/lib/ollama/llama-server", "mib": 21180}])
        self.assertEqual(P.decide(r, TH, 17 * GIB, (), ["ollama"], resident=True), (True, []))

    def test_not_resident_the_same_reading_refuses(self):
        r = calm(mem_available_bytes=14 * GIB, gpu={"name": "X", "vram_total_mib": 24000, "vram_used_mib": 21300})
        self.assertFalse(P.decide(r, TH, 17 * GIB)[0])
