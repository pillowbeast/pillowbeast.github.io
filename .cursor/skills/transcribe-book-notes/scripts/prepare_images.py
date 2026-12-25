#!/usr/bin/env python3
"""Write EXIF-oriented JPEG work copies of notebook or book-page photos."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from PIL import Image, ImageOps

IMAGE_SUFFIXES = {".jpg", ".jpeg", ".png", ".webp", ".heic", ".tif", ".tiff"}


def iter_images(src: Path) -> list[Path]:
    files = [
        path
        for path in src.iterdir()
        if path.is_file() and path.suffix.lower() in IMAGE_SUFFIXES
    ]
    return sorted(files, key=lambda path: path.name.lower())


def prepare_one(src: Path, dest: Path, max_side: int | None) -> tuple[int, int]:
    with Image.open(src) as image:
        oriented = ImageOps.exif_transpose(image)
        rgb = oriented.convert("RGB")
        if max_side and max(rgb.size) > max_side:
            rgb.thumbnail((max_side, max_side), Image.Resampling.LANCZOS)
        dest.parent.mkdir(parents=True, exist_ok=True)
        rgb.save(dest, format="JPEG", quality=92)
        return rgb.size


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Apply EXIF orientation and write JPEG work copies."
    )
    parser.add_argument("--src", required=True, type=Path, help="Folder of source photos")
    parser.add_argument("--out", required=True, type=Path, help="Folder for work copies")
    parser.add_argument(
        "--max-side",
        type=int,
        default=0,
        help="Optional longest-side cap in pixels. 0 keeps the oriented size.",
    )
    args = parser.parse_args()

    src = args.src.expanduser().resolve()
    out = args.out.expanduser().resolve()
    if not src.is_dir():
        print(f"Source folder not found: {src}", file=sys.stderr)
        return 1

    images = iter_images(src)
    if not images:
        print(f"No images found in {src}", file=sys.stderr)
        return 1

    max_side = args.max_side or None
    print(f"{len(images)} image(s) from {src}")
    for index, path in enumerate(images, start=1):
        dest = out / f"{index:02d}_{path.stem}.jpg"
        try:
            width, height = prepare_one(path, dest, max_side)
        except OSError as exc:
            hint = ""
            if path.suffix.lower() == ".heic":
                hint = " Install pillow-heif if HEIC photos fail to open."
            print(f"Failed {path.name}: {exc}.{hint}", file=sys.stderr)
            return 1
        print(f"{path.name} -> {dest.name} ({width}x{height})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
