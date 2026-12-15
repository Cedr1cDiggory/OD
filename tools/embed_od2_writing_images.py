#!/usr/bin/env python3
"""Insert the reviewed OD2 Writing illustrations into the static unit pages."""

from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
FIGURE_CSS = (
    ".writing-model-figure{width:min(100%,640px);margin:0 auto 16px;padding:8px;"
    "border:2px solid var(--line);border-bottom-width:4px;border-radius:18px;background:#fff}"
    ".writing-model-figure img{display:block;width:100%;aspect-ratio:4/3;object-fit:cover;"
    "border-radius:11px}.writing-model-figure figcaption{margin-top:7px;color:var(--soft);"
    "font-size:13px;font-weight:800;text-align:center}"
)


def figure(number: int) -> str:
    return (
        '<figure class="writing-model-figure">'
        f'<img src="assets/images/writing-model.webp" alt="Picture support for the Writing model in Unit {number}" loading="lazy">'
        '<figcaption>Look at the picture, then read the model.</figcaption>'
        '</figure>'
    )


def main() -> None:
    for number in range(1, 19):
        page = ROOT / "public" / "units" / "od2" / f"unit-{number:02d}" / "index.html"
        text = page.read_text(encoding="utf-8")

        if ".writing-model-figure{" not in text:
            if "</style>" not in text:
                raise RuntimeError(f"Could not find </style> in {page}")
            text = text.replace("</style>", FIGURE_CSS + "</style>", 1)

        if 'class="writing-model-figure"' not in text:
            card_marker = '<div class="card model-card">'
            card_start = text.find(card_marker)
            body_marker = '<div class="b">'
            body_start = text.find(body_marker, card_start)
            if card_start < 0 or body_start < 0:
                raise RuntimeError(f"Could not find the Writing model in {page}")
            insert_at = body_start + len(body_marker)
            text = text[:insert_at] + figure(number) + text[insert_at:]

        page.write_text(text, encoding="utf-8")
        print(f"Updated {page.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
