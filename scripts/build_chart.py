"""Build dist/index.html, the cart of the 1,342 foods in the Thrifty Food Plan, from data/basket.csv.

Standard library only. The script stops if a published number does not match.

    python3 scripts/build_chart.py
"""
import csv
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load():
    rows = list(csv.DictReader(open(ROOT / "data/basket.csv")))
    for d in rows:
        for k in ("oz_per_week", "cost_june_2021", "cost_may_2026", "x", "y"):
            d[k] = float(d[k])
        d["r"] = round(max(0.7, 10.81 * math.sqrt(d["cost_may_2026"])), 2)   # area matches cost; 0.7 keeps foods under half a cent visible
    return rows


def main():
    rows = load()
    total = sum(d["cost_may_2026"] for d in rows)
    t21 = sum(d["cost_june_2021"] for d in rows)
    share = lambda oz: round(100 * sum(d["cost_may_2026"] for d in rows if d["oz_per_week"] >= oz) / total)
    got = [len(rows), sum(d["oz_per_week"] >= 2 for d in rows), f"{total:.2f}", f"{t21:.2f}", share(1), share(2), share(3)]
    assert got == [1342, 108, "234.85", "192.84", 90, 83, 79], got
    data = [[d["food"], d["food_group"], round(d["oz_per_week"], 3), d["cost_may_2026"], d["x"], d["y"], d["r"]] for d in rows]
    html = (ROOT / "src/template.html").read_text()
    for k, v in {"/*__D4CSS__*/": (ROOT / "src/d4tp_chart.css").read_text(), "__S1__": str(share(1)), "__S2__": str(share(2)), "__S3__": str(share(3)),
                 "__T21__": f"{t21:.2f}", "__T26__": f"{total:.2f}", "__NCENT__": str(sum(d["cost_may_2026"] < .005 for d in rows)),
                 "__DATA__": json.dumps(data, separators=(",", ":"), ensure_ascii=False)}.items():
        assert html.count(k) == 1, (k, html.count(k))
        html = html.replace(k, v)
    out = ROOT / "dist/index.html"
    out.write_text(html)
    print("wrote", out, f"{out.stat().st_size:,} bytes")


if __name__ == "__main__":
    main()
