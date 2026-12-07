import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent
RESULTS = HERE / "results"

SWEEPS = [
    (3, 7, 20, 8, "sweep_k3.txt"),
    (2, 10, 16, 6, "sweep_k2.txt"),
    (5, 11, 11, 6, "sweep_k5.txt"),
]


def run(cmd, out=None):
    print(" ".join(map(str, cmd)), flush=True)
    cmd = [str(c) for c in cmd]
    text = subprocess.run(cmd, cwd=HERE, check=True, capture_output=True, text=True).stdout
    if out:
        (RESULTS / out).write_text(text)
    print(text, end="")


if __name__ == "__main__":
    RESULTS.mkdir(exist_ok=True)
    run(["cc", "-O2", "-o", "zf", "zf.c"])
    for k, nmin, nmax, smax, out in SWEEPS:
        run(["bash", "sweep.sh", k, nmin, nmax, smax], out)
    run([sys.executable, "check_claims.py"], "check_claims.txt")
    run([sys.executable, "table.py"], "table.txt")
