"""Entry-point checks shared by Linux, macOS, and Windows CI."""
from pathlib import Path
import subprocess
import sys

binary = str(Path(sys.argv[1]).resolve())


def run(*args, data=None, ok=True):
    result = subprocess.run([binary, *args], input=data, text=True, encoding="utf-8", capture_output=True)
    if ok:
        assert result.returncode == 0, result.stderr
    else:
        assert result.returncode != 0, result.stdout
    return result.stdout


out = run("examples/server.log", "--stats", "--no-color")
assert "iz | 9 lines" in out
assert "INFO: 3" in out
assert "2x [ERROR] Connection timed out" in out
assert len(run("examples/server.log", "--level", "error").splitlines()) == 2
assert run("--level", "error", data="error: x\r\nINFO y\n") == "error: x\n"
assert "Usage: iz" in run("--help")
assert run(data="") == ""
for args in [("--level", "nope"), ("--level",), ("--bogus",), ("no-such-log-iz.txt",)]:
    run(*args, ok=False)
assert "\x1b[31m" in run("--color", data="ERROR bad\n")
assert "\x1b" not in run("--no-color", data="ERROR bad\n")
print("CLI checks passed")
