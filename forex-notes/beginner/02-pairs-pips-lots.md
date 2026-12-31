# 02. Pairs, pips, and lots

This note is the arithmetic of a trade. Do the examples with a calculator.

## Base and quote

In EUR/USD, the euro is the **base** currency and the dollar is the **quote** currency. The price tells you how many units of the quote currency buy one unit of the base.

- EUR/USD 1.0850: one euro costs 1.0850 dollars.
- USD/JPY 150.20: one dollar costs 150.20 yen.
- GBP/USD 1.2700: one pound costs 1.2700 dollars.

The first currency is the one whose amount you are sizing. One standard lot of EUR/USD is 100,000 euros. One standard lot of USD/JPY is 100,000 dollars.

## Pip and pipette

A **pip** is the standard small price step.

- Most pairs: one pip is 0.0001. EUR/USD from 1.1000 to 1.1010 is 10 pips.
- Yen pairs: one pip is 0.01. USD/JPY from 150.00 to 150.25 is 25 pips.

Many platforms show one extra digit, a **pipette**, worth one tenth of a pip. On EUR/USD, 1.10025 is 1.1002 plus half a pip. Count the fourth decimal as the pip, and the second decimal on yen pairs.

Gold is different. XAUUSD is commonly quoted to two decimals, so a move from 2650.10 to 2651.10 is one dollar, not one “forex pip.” Brokers also differ on what they call a pip on gold. Read the contract specification, and measure gold in dollars per ounce until that specification is clear.

## Lots

A **lot** is a position size, measured in units of the base currency.

| Name | Units of the base currency |
| --- | --- |
| Standard lot | 100,000 |
| Mini lot | 10,000 |
| Micro lot | 1,000 |

Platforms often write size as 1.00 for one standard lot, 0.10 for one mini lot, and 0.01 for one micro lot. Confirm that mapping on the platform you use. Some gold contracts are not 100,000 units. A common gold lot is 100 ounces, but that is a broker convention, not a law of the market.

## Pip value

Pip value in the quote currency is:

```text
pip value = position size in base units × pip size
```

### Example 1: EUR/USD, dollar account

One micro lot is 1,000 euros. One pip is 0.0001.

```text
1,000 × 0.0001 = 0.10 dollars per pip
```

Ten micro lots, or 0.10 on many platforms, are 10,000 euros:

```text
10,000 × 0.0001 = 1.00 dollar per pip
```

One standard lot:

```text
100,000 × 0.0001 = 10 dollars per pip
```

The “10 dollars a pip” rule is for one standard lot when the dollar is the quote currency. It is a special case.

### Example 2: USD/JPY, dollar account

One standard lot is 100,000 dollars. One pip is 0.01 yen. Pip value arrives in yen, then converts to dollars.

At USD/JPY 150.00:

```text
pip value in yen = 100,000 × 0.01 = 1,000 yen
pip value in dollars = 1,000 / 150.00 ≈ 6.67 dollars
```

The pip value changes as the rate changes. Recalculate when the rate has moved a lot.

### Example 3: a dollar stop, converted to pips

You will risk 20 dollars on a micro-lot idea. A micro lot of EUR/USD is worth 0.10 dollars per pip.

```text
stop distance in pips = 20 / 0.10 = 200 pips
```

A 200-pip stop on a micro lot risks 20 dollars, before spread and slippage. If the chart stop is only 40 pips away, the same 20 dollars of risk needs a larger size:

```text
size in micro lots = risk in dollars / (stop in pips × pip value of one micro lot)
                  = 20 / (40 × 0.10)
                  = 5 micro lots
```

Size follows from risk and stop distance. The next notes on risk use this formula again.

## Profit and loss, before costs

```text
P/L in quote currency = pips gained or lost × pip value
```

Buy 5 micro lots of EUR/USD. Price rises 40 pips.

```text
pip value = 5 × 0.10 = 0.50 dollars
P/L = 40 × 0.50 = 20 dollars
```

If price falls 40 pips, the loss is 20 dollars, before spread. The spread is paid on the way in, and again if you close by crossing the spread.

## Common mistakes

- Using 10 dollars a pip on a pair where the dollar is not the quote currency.
- Calling a gold dollar move a pip without checking the contract.
- Choosing lot size first, and discovering the dollar risk afterward.
- Forgetting that the fifth decimal is a fraction of a pip.

## Check

1. EUR/USD moves from 1.0840 to 1.0865. How many pips is that?
2. USD/JPY moves from 148.10 to 147.85. How many pips is that, and did the dollar rise or fall against the yen?
3. What is the pip value of 3 micro lots of EUR/USD in a dollar account?
4. You will risk 15 dollars. The stop is 30 pips. How many micro lots of EUR/USD is that, ignoring spread?

Write the answers, including the arithmetic, in the practice log.
