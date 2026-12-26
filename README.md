On 7 October 2026 the yield on Japan's 10-year government bonds reached 3.1%, the highest since August 1996. As late as May 2020 it was below zero: lenders were paying Japan to hold their money. This dataset has the yield on Japanese government bonds of 1 to 40 years, for every business day since September 1974.

## What stands out

- **The climb took five years.** The 10-year yield was 0.1% at the end of 2021, 1.1% at the end of 2024 and 2.8% on 24 December 2026.
- **Long bonds set records in October 2026.** The 30-year and 40-year yields both reached 4.2%, the highest since those bonds were first sold, in 1999 and 2007.
- **For four years much of Japan's debt paid less than nothing.** The 10-year yield closed below zero on 453 days between February 2016 and May 2020. The two-year yield was last below zero in January 2024.
- **Those years were policy, not chance.** The Bank of Japan held yields down until March 2024, when it [ended its control of them](https://www.boj.or.jp/en/mopo/mpmdeci/mpr_2024/k240319a.pdf) and its negative interest rate.
- **The record is still far off for shorter bonds.** The 10-year yield was 8.1% in September 1990, and the two-year 12.1% in April 1980.

## Data

- `data/yields.csv`: one row per business day, one column per maturity.

A bond's yield is what a buyer earns a year by paying today's price and holding the bond until it is repaid. When bond prices fall, yields rise.

## Caveats

- **These are market yields, not what Japan pays on all its debt.** Most of its bonds were sold earlier, at lower rates.
- **They are estimates for round maturities.** The ministry works out what a bond with exactly 10 years left would yield, from the 3pm prices of the bonds that exist. Figures from traders can differ by a few hundredths of a percentage point, and a peak within the day can be higher.
- **Not every maturity goes back to 1974.** The 10-year starts in 1986, the 30-year in 1999 and the 40-year in 2007. The one, two and three-year have gaps that start in May 1978 and last up to two years.
- **The source of the prices has changed.** The ministry [says](https://www.mof.go.jp/english/policy/jgbs/reference/interest_rate/qa.htm) it used Tokyo Stock Exchange prices until November 1998 and dealers' quotations until July 2002, before its present method.
- **Yields don't take account of inflation.** Eight per cent in 1990 and 3% now are not directly comparable as a cost.
- **Some Saturdays are in the early years**, up to January 1989.

## Source and licence

Ministry of Finance, Japan, [Interest Rate](https://www.mof.go.jp/english/policy/jgbs/reference/interest_rate/index.htm), retrieved 26 December 2026, under Japan's [Public Data License 1.0](https://www.digital.go.jp/en/resources/open_data/public_data_license_v1.0): free to use, commercially too, if you name the source and say what you changed. That licence allows use under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), which is how we publish this. We joined the ministry's two files and rewrote the dates; the yields are untouched.

## Upkeep

Updated daily, Monday to Friday: a job fetches the ministry's files and checks them before publishing. Each day's yields appear on the next business day. Figures quoted here and in the chart text are as of 24 December 2026.
