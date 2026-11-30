#!/usr/bin/env python3
"""news-image-20261129 S1 entry point (standard library only).

Copies the committed entry.png to the output directory and never raises:
missing $MAKEFUN_OUTPUT_DIR falls back to /output, and a missing output
directory is created. The shipped image is byte-identical to entry.png.
"""
import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        dst = os.path.join(out_dir, "entry.png")
        shutil.copyfile(src, dst)
        print(f"entry.png ({os.path.getsize(dst)} bytes) -> {dst}")
        return 0
    except Exception as exc:  # never raise: report and exit 0 in local runs
        print(f"main.py: could not copy entry.png to {out_dir}: {exc}",
              file=sys.stderr)
        try:
            print(f"entry.png ({os.path.getsize(src)} bytes) at {src}")
        except Exception:
            pass
        return 0


if __name__ == "__main__":
    raise SystemExit(main())
