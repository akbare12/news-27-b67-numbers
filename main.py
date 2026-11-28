#!/usr/bin/env python3
"""Entry point for news-image-20261127 (trial b67, numbers variant).

The front page image is rendered at build time by gen.py (Pillow) and shipped
in this repository as entry.png. This program only copies that file into the
grader's output directory, using the standard library alone.

Why a plain copy, and why it is written this way:
- The grader runs with the standard library only, so this file imports
  nothing but os and shutil. Pillow, numpy or any other third-party module
  would fail the run with ModuleNotFoundError.
- The destination is always MAKEFUN_OUTPUT_DIR/entry.png, never a path next
  to this file, because the repository is mounted read-only at grade time
  and writing beside main.py would raise PermissionError.
- The copy is a single shutil.copyfile call straight to the destination.
  No temporary file and no rename are used: a tempfile would be created
  with mode 0600, and the scorer (running as another user) could not read
  the output. copyfile preserves readable permissions instead.
- Only the destination file itself gets chmod 0644. The output directory
  (and any parent) is never chmodded: the grader runs as user nobody, and
  chmodding a directory it does not own raises PermissionError.
- The program is deterministic: the same entry.png bytes are written on
  every run, so the grader's two runs produce identical output.

Layout of the image (see gen.py for the renderer):
- Masthead: "THE WORLD IN ONE DAY", then the giant serif date
  "Friday 27 November 2026" (27 November in red), the largest text.
- A navy band of six numbers sits ABOVE the three heroes (b67 rotation):
  155 drones, the blocked 45bn EU loan, 83 jet-powered, 110 shot down,
  the 65-65 New Zealand parliament, and Brent at $97.71.
- Three equal hero columns (EU summit fails, 155 drones, NZ 65-65), each
  with drawn art above the headline, a deck, and a WHY IT MATTERS line.
- A 4x3 grid of twelve illustrated cards, each with its source and a
  C (confirmed) / R (reported) badge, then ALSO briefs 16-38, a dotted
  tan world map with numbered pins, a red-bordered DATE CHECK box, and
  a HOW SURE legend. 38 stories, 7 regions, all in English.

Run locally:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
Then out/entry.png holds the submitted image, byte-identical to entry.png.
"""
import os
import shutil


def _source_path():
    """Absolute path of the entry.png shipped beside this file."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.png")


def _dest_path():
    """Absolute path of the grader's output file for this run."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    return os.path.join(out_dir, "entry.png")


def _read_source_bytes(src):
    """Read the shipped image once, so a missing file fails loudly."""
    with open(src, "rb") as handle:
        data = handle.read()
    if len(data) == 0:
        raise ValueError("entry.png is empty")
    if len(data) > 1048576:
        raise ValueError("entry.png exceeds the 1 MiB limit")
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("entry.png is not a PNG file")
    return data


def main():
    """Copy the shipped image to the grader output and verify the bytes."""
    src = _source_path()
    dst = _dest_path()
    data = _read_source_bytes(src)
    parent = os.path.dirname(dst)
    if parent:
        os.makedirs(parent, exist_ok=True)
    shutil.copyfile(src, dst)
    os.chmod(dst, 0o644)
    written = os.path.getsize(dst)
    if written != len(data):
        raise ValueError("copied file size does not match entry.png")
    # Read the destination back and compare byte for byte: the grader runs
    # this program twice and both runs must write the same bytes.
    with open(dst, "rb") as handle:
        if handle.read() != data:
            raise ValueError("copied file bytes do not match entry.png")
    return dst


if __name__ == "__main__":
    print(main())
