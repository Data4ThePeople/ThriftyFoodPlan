# Datasets

## Thrifty Food Plan, 2021: Disaggregated Market Basket (USDA)

Every food in the plan, with pounds and dollars a week for a family of four (two adults ages 20 to 50, children ages 6 to 8 and 9 to 11), at June 2021 prices. From https://www.fns.usda.gov/cnpp/thrifty-food-plan-2021. The file has 3,573 rows. The 1,342 with a cost above zero are in `data/basket.csv`, and they add up to $192.84 a week. Amounts are in the form a shopper buys: beans are canned, for example, even where the food's name says "dry, cooked".

## Consumer Price Index (Bureau of Labor Statistics)

Each food's June 2021 cost was multiplied by the change in one CPI food series from June 2021 to May 2026 (U.S. city average, not seasonally adjusted). The match of foods to series was made in June 2026 with rules based on each food's name. The match list itself was not kept, so `data/basket.csv` holds the two costs, not the series.

Checked December 29, 2026 against the BLS data: the changes for the large foods equal a published series. Some foods have a closer series than the one used (apples, bananas, tomatoes, lettuce, white rice, peanut butter, and canned vegetables for the two kinds of beans). Using those would make the total $234.07 instead of $234.85.

The USDA's own cost of the plan for May 2026 is $235.00 a week.

## Walmart prices for 45 foods

`data/walmart_45_foods.csv`: 30 of the costliest foods in the plan (`core`) and 15 that the plan holds in tiny amounts (`notorious`), with prices seen in late June 2026. Plan costs in this file come from an earlier match of foods to CPI series, so some differ a little from `data/basket.csv`.

- A month is 4.33 weeks. The Walmart cost is the number of whole packages needed for a month, except tilapia, which is priced by weight.
- The orange juice row lists 12.48 ounces for the $3.18 bottle. The bottle holds 52 fluid ounces, and `scripts/pictures.py` uses that size.
- With those rules the 45 foods cost $523 a month at Walmart, compared with $539 in the plan.
- By the pound, 36 of the 45 are at or under the plan's price. Four are above it by less than 3%, and five by more.
- Some package prices are approximate; the `caveat` column says which.

What a Dollar General stocks is modeled from its standard store format, not from a store visit.
