#!/usr/bin/env python3
"""Rebuild warpstorm-setup.zip from deploy/plugin/warpstorm-setup using repo-relative paths."""

import os
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "deploy/plugin/warpstorm-setup"
OUT = ROOT / "deploy/plugin/warpstorm-setup.zip"


def main(_input=None):
    if OUT.exists():
        OUT.unlink()
    with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as z:
        for fn in sorted(os.listdir(SRC)):
            fp = SRC / fn
            if fp.is_file():
                z.write(fp, "warpstorm-setup/" + fn)
    with zipfile.ZipFile(OUT) as z:
        names = z.namelist()
        bad = z.testzip()
        php = z.read("warpstorm-setup/warpstorm-setup.php").decode("utf-8")[:80]
    return {"files": names, "testzip": bad, "php_head": php, "bytes": OUT.stat().st_size}


if __name__ == "__main__":
    print(main())
