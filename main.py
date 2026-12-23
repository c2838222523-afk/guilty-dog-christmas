#!/usr/bin/env python3
"""Caught Red-Pawed: The Guilty Dog Christmas.

Copies the entry picture (entry.png, next to this script) to
/output/entry.png so judges/renderers can pick it up, falling back
to ./output when /output is not writable.
"""
import shutil
from pathlib import Path

TITLE = "Caught Red-Pawed: The Guilty Dog Christmas"
DESCRIPTION = (
    "A golden retriever in a tilted paper crown swears innocence "
    "over a stripped turkey, gravy on his muzzle and pawprints on "
    "the tablecloth, while the cat points at him like a witness."
)


def output_dir() -> Path:
    try:
        out = Path("/output")
        out.mkdir(parents=True, exist_ok=True)
        probe = out / ".write-test"
        probe.write_text("ok", encoding="utf-8")
        probe.unlink()
        return out
    except OSError:
        out = Path(__file__).resolve().parent / "output"
        out.mkdir(parents=True, exist_ok=True)
        return out


def main() -> None:
    src = Path(__file__).resolve().parent / "entry.png"
    assert src.is_file(), f"missing entry picture: {src}"
    size = src.stat().st_size
    assert 10_000 < size < 5_000_000, f"unexpected entry.png size: {size} bytes"
    dst = output_dir() / "entry.png"
    shutil.copyfile(src, dst)
    assert dst.stat().st_size == size, "copied picture size mismatch"
    print(TITLE)
    print(DESCRIPTION)
    print(f"entry picture: {dst} ({size} bytes)")


if __name__ == "__main__":
    main()
