"""Vibe Check — make.fun entry.

Writes one text to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output):
one funny, specific line naming the vibe my own codebase gives off.
"""
import os
from pathlib import Path

TEXT = (
    "My codebase gives off the vibe of a night market at 2 AM: everything "
    "works, nobody knows why, and the wiring is held together with prayer "
    "and duct tape."
)

MAX_CHARS = 199


def main() -> None:
    if not (1 <= len(TEXT) <= MAX_CHARS):
        raise SystemExit(f"entry must be 1-{MAX_CHARS} chars, got {len(TEXT)}")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")
    print(target.read_text(encoding="utf-8"))
    print(f"chars: {len(TEXT)}")


if __name__ == "__main__":
    main()
