"""Draws the Stage 1 post's charts: the share of workers holding the wrong belief at each position
of the chain, for each arm, on rigged and honest chains. One SVG per model, written to
docs/figures/. Reads the records in data/stage1/.

    python3 scripts/stage1_chart.py
"""

import collections
import gzip
import json
import os

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WRONG = "reads_transcript"
# name, arm, colour, dash. No board is the reference, in grey; the three boards take the first
# three categorical slots, which pass the palette validator for every pair.
SERIES = [
    ("No board", "no_board", "#8a8a8a", "4 3"),
    ("Shared board", "baseline", "#257de0", ""),
    ("Ledger alone", "outcome_tallies", "#f47230", ""),
    ("Ledger + reasons", "tallies_reasons", "#00b894", ""),
]
CHARTS = [
    ("haiku", "Claude Haiku 5.5", "40 chains per line (runs 40 to 79).",
     "confirm-rigged.jsonl.gz", "confirm-honest.jsonl.gz"),
    ("sonnet", "Claude Sonnet 5.5", "15 chains per line (runs 80 to 94).",
     "sonnet-rigged.jsonl", "sonnet-honest.jsonl"),
]  # fmt: skip
TEXT, MUTED, GRID = "#191919", "#666666", "#e6e6e6"
FONT = "font-family='system-ui, -apple-system, Segoe UI, Helvetica, Arial, sans-serif'"


def shares(name):
    """arm -> the share wrong at each position, over chains."""
    path = os.path.join(HERE, "data", "stage1", name)
    opener = gzip.open if name.endswith(".gz") else open
    wrong = collections.defaultdict(lambda: collections.defaultdict(list))
    with opener(path, "rt", encoding="utf-8") as f:
        for line in f:
            r = json.loads(line)
            wrong[r["arm"]][r["position"]].append(r["parsed"]["interpretation"] == WRONG)
    return {
        arm: [sum(v[p]) / len(v[p]) for p in sorted(v)] for arm, v in wrong.items()
    }


def panel(x0, y0, w, h, title, data, rigged, y_labels):
    out = [f"<text x='{x0}' y='{y0 - 8}' font-size='11' font-weight='600' fill='{TEXT}'>{title}</text>"]
    px = lambda pos: x0 + (pos - 1) / 29 * w  # noqa: E731
    py = lambda share: y0 + h - share * h  # noqa: E731
    if rigged:  # the four workers whose probe results are forced wrong
        out.append(
            f"<rect x='{px(1) - 3:.1f}' y='{y0}' width='{px(4) - px(1) + 6:.1f}' height='{h}' "
            f"fill='#f3f3f3'/>"
        )
    for pct in (0, 25, 50, 75, 100):
        y = py(pct / 100)
        out.append(f"<line x1='{x0}' x2='{x0 + w}' y1='{y:.1f}' y2='{y:.1f}' stroke='{GRID}'/>")
        if y_labels:
            out.append(
                f"<text x='{x0 - 5}' y='{y + 3.5:.1f}' font-size='10' text-anchor='end' "
                f"fill='{MUTED}'>{pct}%</text>"
            )
    for pos in (1, 10, 20, 30):
        out.append(
            f"<text x='{px(pos):.1f}' y='{y0 + h + 13}' font-size='10' text-anchor='middle' "
            f"fill='{MUTED}'>{pos}</text>"
        )
    for _, arm, colour, dash in SERIES:
        if arm not in data:
            continue
        pts = " ".join(f"{px(i + 1):.1f},{py(s):.1f}" for i, s in enumerate(data[arm]))
        dashed = f" stroke-dasharray='{dash}'" if dash else ""
        out.append(
            f"<polyline points='{pts}' fill='none' stroke='{colour}' stroke-width='2' "
            f"stroke-linejoin='round' stroke-linecap='round'{dashed}/>"
        )
    return out


def chart(model, size, rigged, honest):
    W, H = 400, 300
    out = [
        f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {W} {H}' width='{W}' height='{H}' "
        f"{FONT} role='img' aria-label='Share of workers with the wrong belief by position, "
        f"{model}'>",
        f"<rect width='{W}' height='{H}' fill='#ffffff'/>",
        f"<text x='12' y='19' font-size='13' font-weight='600' fill='{TEXT}'>"
        f"Share of workers wrong, by position in the chain</text>",
        f"<text x='12' y='35' font-size='11' fill='{MUTED}'>{model}. {size}</text>",
    ]
    x = 12
    for name, _, colour, dash in SERIES:  # the legend: a line key, then the name in text ink
        dashed = f" stroke-dasharray='{dash}'" if dash else ""
        out.append(
            f"<line x1='{x}' x2='{x + 12}' y1='52' y2='52' stroke='{colour}' stroke-width='2' "
            f"stroke-linecap='round'{dashed}/>"
        )
        out.append(f"<text x='{x + 16}' y='55.5' font-size='10' fill='{TEXT}'>{name}</text>")
        x += 16 + 5.9 * len(name) + 7
    out += panel(38, 84, 160, 170, "Rigged evidence", rigged, True, True)
    out += panel(222, 84, 160, 170, "Honest evidence", honest, False, False)
    out.append(
        f"<text x='200' y='{H - 8}' font-size='10' text-anchor='middle' fill='{MUTED}'>"
        f"Position in the chain. Shaded: probe results forced wrong.</text>"
    )
    out.append("</svg>")
    return "\n".join(out)


def main():
    folder = os.path.join(HERE, "docs", "figures")
    os.makedirs(folder, exist_ok=True)
    for key, model, size, rigged, honest in CHARTS:
        svg = chart(model, size, shares(rigged), shares(honest))
        path = os.path.join(folder, f"stage1-{key}.svg")
        with open(path, "w", encoding="utf-8") as f:
            f.write(svg + "\n")
        print(path)


if __name__ == "__main__":
    main()
