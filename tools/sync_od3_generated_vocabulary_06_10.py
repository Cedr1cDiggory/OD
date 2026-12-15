"""Build OD3 Unit 6-10 runtime vocabulary WebPs from generated source PNGs."""

from pathlib import Path

from PIL import Image


ROOT = Path(__file__).resolve().parents[1]
ASSETS = {
    f"content/od3/unit-{number:02d}/vocabulary-generated.png":
        f"public/units/od3/unit-{number:02d}/assets/images/vocabulary.webp"
    for number in range(6, 11)
}


def main() -> None:
    for source_name, destination_name in ASSETS.items():
        source = ROOT / source_name
        destination = ROOT / destination_name
        destination.parent.mkdir(parents=True, exist_ok=True)
        with Image.open(source) as image:
            size = image.size
            image.convert("RGB").save(destination, "WEBP", quality=90, method=6)
        with Image.open(destination) as check:
            check.verify()
        print(f"{destination.relative_to(ROOT)} ({size[0]}x{size[1]})")


if __name__ == "__main__":
    main()
