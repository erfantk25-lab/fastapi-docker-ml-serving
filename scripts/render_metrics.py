"""Render a banner-styled SVG dashboard from the latest model metrics.

Usage: uv run python scripts/render_metrics.py
Reads outputs/metrics.json and writes docs/model_metrics.svg.
"""
from __future__ import annotations

import html
import json
from pathlib import Path

METRICS = Path("outputs/metrics.json")
OUTPUT = Path("docs/model_metrics.svg")


def main() -> None:
    if not METRICS.is_file():
        raise SystemExit("outputs/metrics.json not found. Train the model first.")

    metrics = json.loads(METRICS.read_text(encoding="utf-8"))
    required = ("roc_auc", "accuracy")
    missing = [key for key in required if key not in metrics]
    if missing:
        raise SystemExit(f"Missing required metrics: {', '.join(missing)}")

    cards = [
        ("ROC AUC", float(metrics["roc_auc"]), "ranking · held-out test split"),
        ("Accuracy", float(metrics["accuracy"]), "classification · held-out test split"),
    ]
    for threshold in (0.3, 0.4, 0.5, 0.6, 0.7):
        prefix = f"threshold_{threshold:.1f}"
        if all(f"{prefix}_{name}" in metrics for name in ("precision", "recall", "f1")):
            cards.extend(
                [
                    (
                        f"Precision · {threshold:.1f}",
                        float(metrics[f"{prefix}_precision"]),
                        "threshold-specific",
                    ),
                    (
                        f"Recall · {threshold:.1f}",
                        float(metrics[f"{prefix}_recall"]),
                        "threshold-specific",
                    ),
                    (
                        f"F1 · {threshold:.1f}",
                        float(metrics[f"{prefix}_f1"]),
                        "threshold-specific",
                    ),
                ]
            )

    width, card_w, card_h, gap = 1200, 360, 146, 24
    cols = 3
    rows = (len(cards) + cols - 1) // cols
    top, bottom = 96, 34
    height = top + rows * card_h + max(0, rows - 1) * gap + bottom
    parts = [
        (
            f'<svg xmlns="http://www.w3.org/2000/svg" '
            f'width="{width}" height="{height}" '
            f'viewBox="0 0 {width} {height}" role="img" '
            'aria-labelledby="title desc">'
        ),
        '<title id="title">Model evaluation · latest training run</title>',
        (
            f'<desc id="desc">A light blue model metrics dashboard '
            f'with {len(cards)} evaluation metrics from the latest training run.</desc>'
        ),
        "<defs>",
        (
            '<linearGradient id="paper" x1="0" y1="0" x2="1" y2="1">'
            '<stop offset="0" stop-color="#FCFEFF"/>'
            '<stop offset=".56" stop-color="#F6F8FC"/>'
            '<stop offset="1" stop-color="#EDF5FA"/></linearGradient>'
        ),
        (
            '<linearGradient id="blue" x1="0" y1="0" x2="1" y2="1">'
            '<stop offset="0" stop-color="#2493BF"/>'
            '<stop offset=".58" stop-color="#347FAF"/>'
            '<stop offset="1" stop-color="#587FB8"/></linearGradient>'
        ),
        (
            '<linearGradient id="bar" x1="0" y1="0" x2="1" y2="0">'
            '<stop offset="0" stop-color="#2493BF"/>'
            '<stop offset="1" stop-color="#587FB8"/></linearGradient>'
        ),
        (
            '<linearGradient id="panel" x1="0" y1="0" x2="1" y2="1">'
            '<stop offset="0" stop-color="#FFFFFF"/>'
            '<stop offset="1" stop-color="#EAF4F9"/></linearGradient>'
        ),
        (
            '<pattern id="grid" width="24" height="24" '
            'patternUnits="userSpaceOnUse">'
            '<path d="M24 0H0V24" fill="none" stroke="#2493BF" '
            'stroke-opacity=".045"/></pattern>'
        ),
        (
            '<filter id="shadow" x="-30%" y="-30%" width="160%" height="160%">'
            '<feDropShadow dx="0" dy="7" stdDeviation="9" '
            'flood-color="#315D7A" flood-opacity=".10"/></filter>'
        ),
        "</defs>",
        '<rect width="100%" height="100%" rx="26" fill="url(#paper)"/>',
        '<rect width="100%" height="100%" rx="26" fill="url(#grid)"/>',
        (
            f'<rect x="24" y="24" width="{width - 48}" '
            f'height="{height - 48}" rx="25" fill="none" '
            'stroke="#DDE6F1" stroke-width="1.4"/>'
        ),
        f'<path d="M58 42V{height - 42}" stroke="#D8E5EF" stroke-width="1.5"/>',
        '<rect x="44" y="52" width="28" height="28" rx="8" fill="url(#blue)"/>',
        (
            '<text x="58" y="71" text-anchor="middle" '
            'font-family="Inter,Segoe UI,Arial,sans-serif" '
            'font-size="12" font-weight="800" fill="#FFF">E</text>'
        ),
        (
            f'<text x="58" y="{height - 60}" '
            f'transform="rotate(-90 58 {height - 60})" '
            'font-family="Inter,Segoe UI,Arial,sans-serif" '
            'font-size="9" font-weight="700" letter-spacing="2.2" '
            'fill="#6D879B">MODEL QUALITY</text>'
        ),
        (
            '<text x="100" y="70" font-family="Inter,Segoe UI,Arial,sans-serif" '
            'font-size="11.5" font-weight="750" letter-spacing="2.6" '
            'fill="#176782">MODEL EVALUATION  /  LATEST TRAINING RUN</text>'
        ),
        (
            '<path d="M100 84H164" stroke="url(#blue)" '
            'stroke-width="4" stroke-linecap="round"/>'
        ),
        '<g filter="url(#shadow)">',
    ]
    for index, (label, value, note) in enumerate(cards):
        col, row = index % cols, index // cols
        x, y = 36 + col * (card_w + gap), top + row * (card_h + gap)
        parts.append(
            f'<rect x="{x}" y="{y}" width="{card_w}" height="{card_h}" '
            'rx="18" fill="url(#panel)" stroke="#D5E6EF"/>'
        )
    parts.append("</g>")

    for index, (label, value, note) in enumerate(cards):
        col, row = index % cols, index // cols
        x, y = 36 + col * (card_w + gap), top + row * (card_h + gap)
        bar_width = max(0.0, min(1.0, value)) * (card_w - 48)
        safe_label = html.escape(label)
        safe_note = html.escape(note)
        parts.extend(
            [
                (
                    f'<text x="{x + 24}" y="{y + 33}" '
                    'font-family="Inter,Segoe UI,Arial,sans-serif" '
                    'font-size="13" font-weight="750" letter-spacing="1.1" '
                    'fill="#176782">'
                    f'{safe_label}</text>'
                ),
                (
                    f'<text x="{x + 24}" y="{y + 78}" '
                    'font-family="Inter,Segoe UI,Arial,sans-serif" '
                    'font-size="32" font-weight="760" letter-spacing="-1.1" '
                    'fill="#172A42">'
                    f'{value:.3f}</text>'
                ),
                (
                    f'<rect x="{x + 24}" y="{y + 96}" '
                    f'width="{card_w - 48}" height="8" rx="4" '
                    'fill="#DCE8F0"/>'
                ),
                (
                    f'<rect x="{x + 24}" y="{y + 96}" '
                    f'width="{bar_width:.1f}" height="8" rx="4" '
                    'fill="url(#bar)"/>'
                ),
                (
                    f'<text x="{x + 24}" y="{y + 129}" '
                    'font-family="Inter,Segoe UI,Arial,sans-serif" '
                    'font-size="11" fill="#6D879B">'
                    f'{safe_note}</text>'
                ),
            ]
        )

    parts.extend(
        [
            (
                f'<text x="{width - 42}" y="{height - 20}" text-anchor="end" '
                'font-family="Inter,Segoe UI,Arial,sans-serif" '
                'font-size="9.5" font-weight="700" letter-spacing="1.5" '
                'fill="#6D879B">REPRODUCIBLE · TRACEABLE · DATA-DRIVEN</text>'
            ),
            "</svg>",
        ]
    )
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text("\n".join(parts), encoding="utf-8")
    print(f"Wrote {OUTPUT} from {METRICS}")


if __name__ == "__main__":
    main()
