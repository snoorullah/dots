"""The model-endpoint bridge. Pure stdlib, runs as a script (it is also executed INSIDE the sandbox).

The sandbox has an empty network namespace, so the agent cannot reach the model endpoint directly. Two
halves of a pipe cross the boundary through a unix socket in the run's bridge directory:

  host    python bridge.py host   --sock S --target PORT          listens on S, connects to 127.0.0.1:PORT
  inside  python bridge.py inside --sock S --port PORT [--seed SRC DST] -- CMD...
                                                                   copies SRC (read-only) to DST (writable) first,
                                                                   listens on 127.0.0.1:PORT (same port, so
                                                                   the agent's endpoint URL is unchanged),
                                                                   connects to S, runs CMD, exits with its code

Nothing but that one port is reachable from inside: no DNS, no internet, no other host service.
"""
import argparse
import os
import shutil
import socket
import subprocess
import sys
import threading
import time


def _pump(src: socket.socket, dst: socket.socket) -> None:
    try:
        while True:
            data = src.recv(65536)
            if not data:
                break
            dst.sendall(data)
    except OSError:
        pass
    finally:
        try:
            dst.shutdown(socket.SHUT_WR)
        except OSError:
            pass


def _splice(a: socket.socket, b: socket.socket) -> None:
    t = threading.Thread(target=_pump, args=(a, b), daemon=True)
    t.start()
    _pump(b, a)
    t.join()
    a.close()
    b.close()


def _serve(listener: socket.socket, connect) -> None:
    def one(conn):
        try:
            other = connect()
        except OSError:
            conn.close()
            return
        _splice(conn, other)

    while True:
        try:
            conn, _ = listener.accept()
        except OSError:
            return
        threading.Thread(target=one, args=(conn,), daemon=True).start()


def _watch_parent() -> None:
    """Exit when the process that started us is gone (the harness killed it)."""
    parent = os.getppid()

    def loop():
        while os.getppid() == parent:
            time.sleep(0.5)
        os._exit(1)

    threading.Thread(target=loop, daemon=True).start()


def _unix(path: str):
    def connect():
        s = socket.socket(socket.AF_UNIX)
        s.connect(path)
        return s
    return connect


def _tcp(port: int):
    def connect():
        return socket.create_connection(("127.0.0.1", port), timeout=10)
    return connect


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="side", required=True)
    h = sub.add_parser("host")
    h.add_argument("--sock", required=True)
    h.add_argument("--target", type=int, required=True)
    i = sub.add_parser("inside")
    i.add_argument("--sock", required=True)
    i.add_argument("--port", type=int, required=True)
    i.add_argument("--seed", nargs=2, metavar=("SRC", "DST"), help="copy SRC to DST before the command starts")
    argv = sys.argv[1:] if argv is None else list(argv)
    cmd = []
    if "--" in argv:  # everything after the first `--` is the command, untouched by argparse
        k = argv.index("--")
        argv, cmd = argv[:k], argv[k + 1:]
    a = ap.parse_args(argv)
    if a.side == "host":
        _watch_parent()
        if os.path.exists(a.sock):
            os.unlink(a.sock)
        ls = socket.socket(socket.AF_UNIX)
        ls.bind(a.sock)
        os.chmod(a.sock, 0o600)
        ls.listen(64)
        _serve(ls, _tcp(a.target))
        return 0
    if not cmd:
        ap.error("inside needs `-- CMD...`")
    if a.seed:  # an agent writes into its own config dir (credential store); the original stays read-only
        shutil.copytree(a.seed[0], a.seed[1], dirs_exist_ok=True)
    ls = socket.socket()
    ls.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    ls.bind(("127.0.0.1", a.port))
    ls.listen(64)
    threading.Thread(target=_serve, args=(ls, _unix(a.sock)), daemon=True).start()
    try:
        rc = subprocess.run(cmd).returncode
    except OSError as e:
        print(f"bridge: cannot run {cmd[:1]}: {e}", file=sys.stderr)
        return 127
    return rc if rc >= 0 else 128 - rc


if __name__ == "__main__":
    sys.exit(main())
