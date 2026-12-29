# Thrifty Food Plan

A chart of the 1,342 foods in the USDA Thrifty Food Plan, 2021, the grocery basket that sets the maximum SNAP benefit. Each circle is one food, sized by its weekly cost for a family of four at May 2026 prices.

## Links

- Chart: https://data4thepeople.github.io/ThriftyFoodPlan/
- How it was built: https://www.data4thepeople.com/p/visualizing-the-food-basket/
- Follow-up post: https://www.data4thepeople.com/p/accountability-is-patriotism/

## What's here

- `dist/index.html`: the chart, one self-contained page. GitHub Pages serves this folder.
- `src/`: the chart's template and style sheet.
- `data/basket.csv`: every food, with its form, food group, ounces a week, June 2021 cost and May 2026 cost, and its position in the cart.
- `data/walmart_45_foods.csv`: 45 foods from the plan with Walmart prices from late June 2026, used in the follow-up post.
- `scripts/build_chart.py`: builds the chart. It stops if a published number does not match.
- `scripts/pictures.py`: draws the pictures and covers for the two posts.
- `DATASETS.md`: what each dataset is and its known limits.

## Data sources

| Source | Used for |
|---|---|
| USDA, Thrifty Food Plan, 2021, Disaggregated Market Basket | The foods, weekly amounts and June 2021 costs |
| U.S. Bureau of Labor Statistics, Consumer Price Index, U.S. city average, not seasonally adjusted | Moving each food's cost from June 2021 to May 2026 |
| Walmart prices, seen in late June 2026 | The comparison of 45 foods |

## How to rebuild

```sh
python3 scripts/build_chart.py
```

`scripts/pictures.py` also needs matplotlib, Pillow and the Data 4 The People chart theme, which is not in this repo.

## Method notes

- A food counts as a grocery if the plan calls for at least 2 ounces a week. There are 108, and they make up 83% of the cost. The other 1,234 are fractions.
- The May 2026 costs are our estimates, not prices published by the USDA. They add up to $234.85 a week, up from $192.84 in June 2021.
- The amounts of food are unchanged from the 2021 plan.
