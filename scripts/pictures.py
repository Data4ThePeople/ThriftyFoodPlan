"""Pictures for the two food basket posts, in the new site design. Written to images/v2/ of each post in research-projects.

  cart cover    the cart from data/basket.csv (visualizing-the-food-basket)
  Walmart       plan budget and Walmart cost for the 14 costliest of the 45 foods (accountability-is-patriotism)
  Dollar store  the ten foods a standard Dollar General does not stock
  Cheeto cover  new words beside the photo from the first cover

Needs matplotlib and Pillow, and the shared chart theme in ~/.claude/d4tp-process.

    python scripts/pictures.py <folder with the first cover's photo>
"""
import csv
import math
import os
import sys
from pathlib import Path

sys.path.insert(0, os.path.expanduser("~/.claude/d4tp-process"))
import d4tp_chart_style as d4  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.path import Path as P  # noqa: E402
from matplotlib.patches import Circle, PathPatch  # noqa: E402
from PIL import Image  # noqa: E402

from build_chart import ROOT, load  # noqa: E402

POSTS = ROOT.parent / "research-projects" / "posts"
CART = POSTS / "visualizing-the-food-basket/images/v2"
ESSAY = POSTS / "accountability-is-patriotism/images/v2"
W, H = 1680, 1080
WEEKS = 4.33            # weeks in a month, as in the first version
BLUE, ORANGE, GRAY = d4.ACCENT, d4.SERIES[1], "#8a939d"
d4.use()


def px(n):
    return n * 72 / d4.DPI


def cover(kicker, headline, subline, H=H):
    fig = plt.figure(figsize=(W / d4.DPI, H / d4.DPI), dpi=d4.DPI)
    y = (H - (40 + 62 + 76 * len(headline) + 26 + 48 * len(subline))) // 2 - 20
    fig.add_artist(plt.Rectangle((140 / W, 1 - (y + 8) / H), 64 / W, 8 / H, color=BLUE, transform=fig.transFigure))

    def t(y, s, size, font, c, w):
        fig.text(140 / W, 1 - y / H, s, fontsize=px(size), family=font, color=c, fontweight=w, va="top")
    t(y + 40, kicker, 30, "Inter", BLUE, "semibold")
    y += 102
    for s in headline:
        t(y, s, 64, "Schibsted Grotesk", d4.TEXT, "bold")
        y += 76
    y += 26
    for s in subline:
        t(y, s, 36, "Inter", d4.TEXT_MUTED, "normal")
        y += 48
    t(H - 138, "Data 4 The People", 28, "Inter", d4.TEXT, "semibold")
    return fig


def cart_cover(share=False):
    h = 882 if share else H
    fig = cover("INTERACTIVE CHART", ["The food basket", "that decides", "SNAP benefits"], ["1,342 foods, sized by", "weekly cost"], h)
    size = 700 if share else 780
    ax = fig.add_axes([770 / W, 1 - ((h + size) / 2) / h, 780 / W, size / h])
    ax.axis("off"); ax.set_aspect("equal"); ax.set_xlim(178, 734); ax.set_ylim(722, 208)
    for d in load():
        buy = d["oz_per_week"] >= 2
        ax.add_patch(Circle((d["x"], d["y"]), d["r"], fc=BLUE if buy else ORANGE, alpha=.85 if buy else .75, lw=0))
    M, L, C = P.MOVETO, P.LINETO, P.CURVE3
    v = [((188, 242), M), ((198, 266), L), ((206, 300), C), ((250, 300), C), ((720, 300), L), ((600, 590), L), ((280, 590), L), ((250, 300), L), ((310, 590), M), ((335, 672), L), ((560, 672), L), ((580, 590), L)]
    ax.add_patch(PathPatch(P([a for a, _ in v], [b for _, b in v]), fc="none", ec=GRAY, lw=2.2, joinstyle="round", capstyle="round"))
    for x in (335, 560):
        ax.add_patch(Circle((x, 694), 21, fc="none", ec=GRAY, lw=2.2))
        ax.add_patch(Circle((x, 694), 4, fc="none", ec=GRAY, lw=2.2))
    out(fig, CART / f"visualizing-the-food-basket-{'share-1200x630' if share else 'hero-1680x1080'}.png", share)


def out(fig, p, share=False):
    p.parent.mkdir(parents=True, exist_ok=True)
    d4.save(fig, p); plt.close(fig)
    if share:
        Image.open(p).convert("RGB").resize((1200, 630), Image.LANCZOS).save(p)
    print("wrote", p)


def audit():
    rows = list(csv.DictReader(open(ROOT / "data/walmart_45_foods.csv")))
    for d in rows:
        oz, pack, price = float(d["oz_per_week"]) * WEEKS, float(d["smallest_pkg_oz"]), float(d["smallest_pkg_price"])
        if d["item"].startswith("Orange juice"):
            pack = 52 * 1.04                     # the $3.18 bottle holds 52 fluid ounces; the file lists 12.48
        d["budget"] = float(d["spend_wk"]) * WEEKS
        d["walmart"] = oz / 16 * price if d["item"].startswith("Fish, tilapia") else math.ceil(oz / pack - 1e-9) * price   # tilapia is priced by weight
    b, w = sum(d["budget"] for d in rows), sum(d["walmart"] for d in rows)
    assert (round(b), round(w), round(100 * w / b)) == (539, 523, 97), (b, w)
    return rows


NAMES = {"Bread, whole wheat": "Whole wheat bread", "Carrots": "Carrots", "Apples": "Apples", "Chicken breast, fried": "Breaded chicken breast", "Milk, low fat": "Low-fat milk", "Orange juice": "Orange juice",
         "Potatoes": "Potatoes", "Broccoli": "Frozen broccoli", "Peanut butter": "Peanut butter", "Fish, tilapia": "Tilapia", "Egg": "Eggs", "Bananas": "Bananas", "Chicken, nuggets": "Chicken nuggets", "Tomatoes": "Tomatoes",
         "Lettuce": "Lettuce", "Oranges": "Oranges", "Cucumber": "Cucumbers", "Watermelon": "Watermelon", "Sweet potato": "Sweet potatoes"}


def name(item):
    return next(v for k, v in NAMES.items() if item.startswith(k))


def walmart(rows):
    top = sorted(rows, key=lambda d: -d["budget"])[:14]
    w, h = 1600, 1640
    fig = plt.figure(figsize=(w / d4.DPI, h / d4.DPI), dpi=d4.DPI)
    ax = fig.add_axes([470 / w, 30 / h, 1010 / w, (h - 150) / h])
    ax.axis("off"); ax.set_xlim(0, 60); ax.set_ylim(13.6, -.6)
    for i, d in enumerate(top):
        ax.text(-1.2, i, name(d["item"]), ha="right", va="center", fontsize=px(36), color=d4.TEXT)
        for dy, k, c, tc, wt in ((-.19, "budget", "#b9bfc6", d4.TEXT_MUTED, "normal"), (.19, "walmart", BLUE, BLUE, "semibold")):
            ax.barh(i + dy, d[k], .34, color=c)
            ax.text(d[k] + .7, i + dy + .01, f"${d[k]:.0f}", va="center", fontsize=px(32), color=tc, fontweight=wt)
    fig.text(470 / w, 1 - 60 / h, "Plan budget", fontsize=px(36), fontweight="semibold", color=d4.TEXT_MUTED, va="center")
    fig.text(720 / w, 1 - 60 / h, "Cost at Walmart", fontsize=px(36), fontweight="semibold", color=BLUE, va="center")
    out(fig, ESSAY / "walmart-price-and-plan-budget.png")
    print([(name(d["item"]), round(d["budget"]), round(d["walmart"])) for d in top])


def dollar_store(rows):
    fresh = ("Carrots", "Apples", "Potatoes", "Bananas", "Tomatoes", "Lettuce", "Oranges", "Cucumber", "Watermelon", "Sweet potato")
    r = sorted((d for d in rows if d["item"].startswith(fresh)), key=lambda d: -float(d["spend_wk"]))
    assert len(r) == 10 and round(sum(float(d["spend_wk"]) for d in r), 2) == 41.32
    w, h = 1600, 1000
    fig = plt.figure(figsize=(w / d4.DPI, h / d4.DPI), dpi=d4.DPI)
    ax = fig.add_axes([350 / w, 40 / h, 1100 / w, (h - 80) / h])
    ax.axis("off"); ax.set_xlim(0, 9.6); ax.set_ylim(9.5, -.5)
    for i, d in enumerate(r):
        v = float(d["spend_wk"])
        ax.barh(i, v, .62, color=BLUE)
        ax.text(-.15, i, name(d["item"]), ha="right", va="center", fontsize=px(38), color=d4.TEXT)
        ax.text(v + .12, i, f"${v:.2f}", va="center", fontsize=px(36), color=d4.TEXT, fontweight="semibold")
    out(fig, ESSAY / "foods-missing-at-dollar-general.png")


def cheeto_cover(photo, share=False):
    h = 882 if share else H
    fig = cover("ACCOUNTABILITY IS PATRIOTISM", ["The government's", "daily Cheeto ration", "for a family of four"], ["1.2 Cheetos a day,", "for the whole family"], h)
    im = Image.open(photo).convert("RGB").crop((900, H - h, W, H))
    ax = fig.add_axes([900 / W, 0, 780 / W, 1])
    ax.axis("off")
    ax.imshow(im, aspect="auto")
    out(fig, ESSAY / f"accountability-is-patriotism-{'share-1200x630' if share else 'hero-1680x1080'}.png", share)


if __name__ == "__main__":
    cart_cover(); cart_cover(share=True)
    rows = audit()
    walmart(rows); dollar_store(rows)
    if len(sys.argv) > 1:
        for share in (False, True):
            cheeto_cover(Path(sys.argv[1]) / "cheeto-cover-1680x1080.png", share)
