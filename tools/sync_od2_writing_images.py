#!/usr/bin/env python3
"""Build optimized OD2 Writing model illustrations from reviewed PNG sources."""

from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageOps


ROOT = Path(__file__).resolve().parents[1]
MAX_SIZE = (1280, 960)


def main() -> None:
    for number in range(1, 19):
        source = ROOT / "content" / "od2" / f"unit-{number:02d}" / "writing-generated.png"
        destination = (
            ROOT
            / "public"
            / "units"
            / "od2"
            / f"unit-{number:02d}"
            / "assets"
            / "images"
            / "writing-model.webp"
        )
        if not source.exists():
            raise FileNotFoundError(source)

        destination.parent.mkdir(parents=True, exist_ok=True)
        with Image.open(source) as opened:
            image = ImageOps.exif_transpose(opened).convert("RGB")
            image.thumbnail(MAX_SIZE, Image.Resampling.LANCZOS)
            image.save(destination, "WEBP", quality=88, method=6)
            print(
                f"Unit {number:02d}: {source.relative_to(ROOT)} -> "
                f"{destination.relative_to(ROOT)} ({image.width}x{image.height})"
            )


if __name__ == "__main__":
    main()
