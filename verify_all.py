"""Run Python, Go, and Node checks with zero external dependencies."""
from __future__ import annotations

import subprocess
import sys


def main() -> int:
    cmds = (
        [sys.executable, "-B", "-m", "unittest", "discover", "-s", "tests", "-v"],
        ["go", "test", "-v", "./gocalc/..."],
        ["node", "--test", "jscalc/util.test.mjs"],
    )
    for cmd in cmds:
        proc = subprocess.run(cmd, check=False)
        if proc.returncode != 0:
            return proc.returncode
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
