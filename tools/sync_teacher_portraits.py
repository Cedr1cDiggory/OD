#!/usr/bin/env python3
"""Create consistent optimized teacher portraits for the faculty webpage."""

from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageOps


ROOT = Path(__file__).resolve().parents[1]
SOURCE_DIR = ROOT / "content" / "teachers" / "generated"
DESTINATION_DIR = ROOT / "public" / "assets" / "images"
TEACHERS = ("hefzi", "william", "junho", "kyle", "geoffrey", "haodong", "serena")
OUTPUT_SIZE = (960, 1200)


def main() -> None:
    DESTINATION_DIR.mkdir(parents=True, exist_ok=True)
    for teacher in TEACHERS:
        source = SOURCE_DIR / f"teacher-{teacher}.png"
        destination = DESTINATION_DIR / f"teacher-{teacher}.webp"
        if not source.exists():
            raise FileNotFoundError(source)

        with Image.open(source) as opened:
            image = ImageOps.exif_transpose(opened).convert("RGB")
            image = ImageOps.fit(
                image,
                OUTPUT_SIZE,
                method=Image.Resampling.LANCZOS,
                centering=(0.5, 0.42),
            )
            image.save(destination, "WEBP", quality=90, method=6)
            print(
                f"{teacher}: {source.relative_to(ROOT)} -> "
                f"{destination.relative_to(ROOT)} ({image.width}x{image.height})"
            )


if __name__ == "__main__":
    main()
