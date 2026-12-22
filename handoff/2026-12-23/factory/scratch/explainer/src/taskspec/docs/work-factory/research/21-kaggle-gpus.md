# 21 - Kaggle free GPUs as bench workers

Researched 2026-12-08. $0, public pages only, no account, no API key.

## TL;DR

1. Kaggle gives 30 GPU-h/week on 2x T4 (32 GB VRAM), 12 h sessions. Hardware fits 27B Q4 and 35B-A3B IQ2.
2. Blockers: bubblewrap very likely fails (no userns in container), ToS bans "server farming", one reported ban for an LLM-server notebook.
3. Verdict: NOT a primary worker. Optional experimental worker for the 4B/MoE tier only, after a 10-minute `bwrap` probe.

---

## Source quality (read first)

> Kaggle's own docs/ToS pages are JS-rendered; WebFetch/curl returned only titles.

So most numbers below are secondary sources. Tags:

- [S] docs/ToS (only via search-engine snippets of kaggle.com/terms, /aup)
- [V] published measurement
- [U] inferred, unverified

---

## 1. Quota and hardware

| Item | Value | Tag | Source |
|---|---|---|---|
| GPU quota | 30 h/week, rolling, resets Sat 00:00 UTC | [V] | aiagentskit.com 2026-11-28 |
| GPU type | `GPU T4 x2` (2x16 GB), phone-verified accounts | [V] | aiagentskit.com 2026-11-28 |
| P100 | Retired 2026-09-15 (secondary report only) | [V] | web search summary, unconfirmed on kaggle.com |
| Other accel | CLI lists T4, L4, A100, H100, TPU v5e/v6e; some are competition/admin only | [S] | kaggle-api `docs/kernels.md` |
| TPU quota | 20 h/week, separate pool | [V] | web search summary |
| RAM | ~29-30 GB | [V] | aiagentskit.com |
| CPU | 4 vCPU | [V] | aiagentskit.com |
| Disk | 20 GB persisted in `/kaggle/working`; datasets read-only in `/kaggle/input` | [V] | aiagentskit.com |
| Scratch disk | larger ephemeral area exists (size not confirmed) | [U] | memory, not verified |
| Max session | 12 h (CPU/GPU), 9 h TPU | [V] | Kaggle Book / dev.to 2026 |
| Idle timeout | ~20 min interactive; none for background commit run | [V]/[U] | aiagentskit.com |
| Concurrent sessions | NOT FOUND in any source | - | - |
| Quota counting | Interactive session burns quota even when idle | [V] | NVIDIA / search summary |

Concurrent sessions: assume 1 GPU session [U]. Check in UI before relying.

---

## 2. Internet, downloads, storage

| Item | Finding | Tag |
|---|---|---|
| Internet | Per-notebook toggle; hidden until phone verified | [V] fast.ai forum |
| Phone | SMS verification required for internet and GPU | [V] |
| HF download speed | No Kaggle-specific number published | - |
| HF caveat | Large-file speed often drops 50 MB/s to 5-6 MB/s (general, not Kaggle) | [V] HF forum |
| 20 GB at 50 MB/s | ~7 min; at 6 MB/s ~55 min | [U] |
| Dataset cap | 100 GB per private dataset (older), 200 GB (newer docs); total private quota same | [S] via Packt / search |
| Dataset file rule | max ~50 top-level files | [S] via search |
| Model cache pattern | Private Kaggle Dataset holds GGUF + prebuilt llama.cpp binaries | [V] |
| Startup w/ cache | 5-6 min per session; ~5 s to copy binaries | [V] dev.to |

Cache design: GGUFs as a private Dataset mount at `/kaggle/input` with no download and no copy. 27B Q4 (17 GB) + 24 GB MoE + 4B fit well inside 100 GB.

---

## 3. Unattended and programmatic runs

| Capability | Finding | Tag |
|---|---|---|
| Start via API | `kaggle kernels push -p DIR [--accelerator ID] [--timeout S] [--no-run]` | [S] kaggle-api docs |
| Status | `kaggle kernels status owner/slug` | [S] |
| Fetch results | `kaggle kernels output owner/slug -p PATH [--file-pattern RE] -o` | [S] |
| Metadata fields | `enable_gpu`, `enable_internet`, `machine_shape` (e.g. `NvidiaTeslaT4`), `dataset_sources`, `model_sources`, `kernel_sources` | [S] |
| Background run | "Save & Run All (Commit)" up to 12 h, no browser open | [V] aiagentskit.com |
| Scheduling | Kaggle has UI notebook scheduling; no documented API cron found | [U] |
| Quota CLI | `kaggle quota` mentioned | [V] one source, unconfirmed |
| GPU selection | One dev.to author said it needed browser clicks; `machine_shape`/`--accelerator` now exists | [V]/[S] |

Loop shape: push -> poll status -> pull output -> score locally. Researcher edits must go in as a pushed dataset or kernel source, since each run is a fresh container.

---

## 4. llama.cpp on T4

| Item | Finding | Tag | Source |
|---|---|---|---|
| CUDA build | Works on T4 (sm_75). Source build ~26 min; prebuilt sm75 binaries exist on HF | [V] | llcuda docs; HF `WJO/llama-cpp-b10355-colab-t4-sm75` |
| P100 (sm_60) | Moot, retired | [V] | - |
| Multi-GPU | Layer split over PCIe works; NCCL needs P2P off | [V] | llamatelemetry FAQ |
| Llama 3.1 8B, dual T4 | ~28-40 tok/s (their figure) | [V] weak | llamatelemetry |
| 1B Q4_K_M, single T4 | ~80-120 tok/s | [V] weak | llamatelemetry |
| Qwen3.6-35B-A3B UD-Q4_K_XL (~22 GB) | Runs fully on 2xT4 VRAM; tok/s NOT stated | [V] | dev.to (Kaggle + cloudflared) |
| 27B dense Q4 on 2xT4 | NO published number found | - | - |
| 30B-A3B on 2xT4 | NO published number found | - | - |

My estimates [U]:

| Model | est. gen tok/s on 2xT4 |
|---|---|
| 27B dense Q4, layer split | ~8-12 (T4 ~320 GB/s each, split is serial) |
| 30B-A3B Q4 | ~35-60 |
| 35B-A3B IQ2 | ~30-50 |
| 4B Q4 | ~60-90 |

T4 has no bf16 and weak prompt processing; agent loops with long prompts will be prefill-bound. 20B-param embedding table lazily read from `/kaggle/input` is fine (page cache, 29 GB RAM).

---

## 5. bubblewrap / user namespaces

| Item | Finding | Tag |
|---|---|---|
| Direct evidence | None found for Kaggle + bwrap | - |
| Typical result | Multi-tenant containers withhold CAP_SYS_ADMIN, `bwrap` fails "No permissions to create a new namespace" | [V] generic |
| Kaggle runtime | I believe notebooks run under gVisor (runsc) | [U] unverified |
| Likelihood bwrap works | Low | [U] |

Probe (do on first run, 1 min): `unshare -Ur true; bwrap --unshare-all --ro-bind / / true; dmesg | head -1; cat /proc/sys/user/max_user_namespaces; id`

Isolation if bwrap fails:

1. The notebook container itself is the sandbox: ephemeral, no secrets, output-only pull.
2. Run pi as a separate unprivileged uid via `su`/`setpriv` (only if root in container).
3. `proot` (ptrace, no userns) for FS view; slow, fragile.
4. Landlock via a wrapper, only if gVisor exposes it [U].
5. Egress: cannot filter; Internet is on/off only. Agents get full internet.

Cost of no bwrap: bench results differ from local runs (different isolation). Not comparable scores unless the sandbox only affects safety, not behaviour.

---

## 6. ToS

| Clause | Effect | Tag |
|---|---|---|
| AUP: abusing resources incl. cryptomining, DDoS, "server farming" | Prohibited | [S] kaggle.com/aup (snippet) |
| Terms: multiple individuals under one User ID; multiple accounts | Prohibited. One account assumed: OK | [S] kaggle.com/terms (snippet) |
| Violation | Grounds for termination | [S] |
| LLM inference / agent eval | No explicit ban found | [U] |
| Automation via official API | Official `kaggle` CLI exists and is documented | [S] |
| Tunnel serving (cloudflared) | Looks like a public server; this is the risky pattern | [U] |
| Ban report | One dev.to commenter: banned after two runs, "server farm" | [V] anecdote, 2026 |

Reading [U]: running an LLM server only for your own job inside the notebook is "compute for your notebook", gray. Serving it outward via a tunnel for a remote bench is the likeliest trigger. Run the whole bench inside the notebook, no tunnel.

Risk: single personal account is also your Kaggle identity; a ban loses it. No appeal path found.

---

## 7. Verdict

> Not worth wiring as a primary worker. Marginal, optional, low priority.

Why not:

1. Likely no `bwrap`, so the sandboxed bench harness does not run as designed.
2. Ban risk with one account, vague "server farming" rule.
3. 30 h/week is ~1.2 days of GPU. Your local 4090 does 190 tok/s on the 30B-A3B tier; T4x2 is ~5-10x slower.
4. Each session needs a cold start (5-6 min) and fresh checkout; no persistent state beyond a pushed dataset.

Job fit:

| Job | Fit | Why |
|---|---|---|
| 4B model bench runs | Good | Fits one T4, ~60-90 tok/s est. |
| 30B-A3B / 35B-A3B MoE | OK | Fits 32 GB VRAM, tok/s acceptable |
| 27B dense Q4 | Poor | ~8-12 tok/s est., agent loops take hours |
| Autoresearch researcher agent | No | Needs API/LLM and edit loop; keep local |
| Anything needing bwrap parity | No (unless probe passes) | - |
| Egress-filtered / secret-bearing runs | No | Cannot filter egress |

Projected runs/week [U]. Assume 25 usable h (30 minus cold starts and failures), 3 sessions of ~8 h:

| Tier | Assumed run length | Runs/week |
|---|---|---|
| 4B | ~20 min | ~70 |
| 30B-A3B / 35B IQ2 | ~45 min | ~30 |
| 27B dense | ~2 h | ~10 |

Run length is my guess, not measured. Rescale with your real local wall time x (4090 tok/s / T4x2 tok/s).

If you try it anyway, in order:

1. Create account later by you (I did not). Verify phone, enable internet.
2. Upload GGUFs + prebuilt sm75 llama-server as a private Dataset.
3. Run the bwrap probe in a notebook. If it fails, stop or accept container-only isolation.
4. One 4B run end to end via `kernels push` -> `status` -> `output`. Compare score to local.
5. Never tunnel out; cap at 1-2 commits a night.

## Sources

- https://www.kaggle.com/terms and https://kaggle.com/aup (accessed 2026-12-08; text via search snippets only)
- https://raw.githubusercontent.com/Kaggle/kaggle-api/main/docs/kernels.md and `kernels_metadata.md` (2026-12-08)
- https://aiagentskit.com/blog/google-colab-vs-kaggle-notebooks-free-gpu/ (2026-11-28)
- https://dev.to/tahsine/free-35b-multimodal-llm-server-on-kaggle-gpu-accessible-from-any-openai-compatible-client-4m2h (page date shown "May 19, 2024" is inconsistent with the Qwen3.6 content; treat as 2026)
- https://llamatelemetry.github.io/project/faq (undated)
- https://developer.nvidia.com/blog/how-kaggle-makes-gpus-accessible-to-5-million-data-scientists/ (2020-10-26, outdated P100 era)
- https://forums.fast.ai/t/96280/27 (internet needs phone verification)
- https://huggingface.co/TheBloke/Falcon-180B-GPTQ/discussions/2 (HF speed drop)
- https://huggingface.co/WJO/llama-cpp-b10355-colab-t4-sm75 (prebuilt sm75)
- https://dev.to/dev_yadav_26252073f3a3761/kaggle-gave-you-12-hours-your-training-job-needed-more-32fc (12 h limit, March)

Not found: Kaggle concurrent-session limit, any 27B/30B-A3B tok/s on 2xT4, any Kaggle + bwrap report, Kaggle's own HF download speed.
