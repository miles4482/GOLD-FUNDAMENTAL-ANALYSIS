# 05. An event study

An event study measures what prices did around a repeated event. Here the event is the FOMC decision. The method is descriptive first. Prediction comes after the measurement is stable.

## Question, written before the data

Pick one primary question. Examples:

- On FOMC days, what is the median change in XAUUSD from 1:55 p.m. to 3:30 p.m. ET?
- Is that change different on hawkish path surprises and dovish path surprises?
- Is the gold reaction larger when the prior-day MOVE is in the stressed regime?

Secondary questions can wait. A table that tries to answer every question at once will be sliced until a pattern appears by chance.

## Sample

Define the sample in words:

- Scheduled FOMC decision days from a start date to an end date
- Unscheduled meetings listed separately, because the clock and the surprise differ
- SEP meetings tagged
- Meetings with another high-impact US release inside the windows tagged, or excluded by a rule set in advance

Eight meetings a year means a five-year sample is about 40 decisions. That is enough for a careful description and too small for a confident trading rule. Say so in the write-up.

## Variables

Store one row per meeting.

**Event fields**

- Date, SEP flag, decision, change in basis points, vote
- Priced mode and implied probabilities, with the timestamp of the snapshot
- Path label, using the frozen rule from note 02

**Price fields, with source and timezone**

- XAUUSD at each window time
- EUR/USD or a dollar index at the same times
- 2-year yield, 10-year yield, and 10-year real yield if available
- MOVE prior close, decision-day close, next close

**Derived fields**

```text
gold_statement = XAUUSD_14:25 − XAUUSD_13:55
gold_press = XAUUSD_15:30 − XAUUSD_14:25
gold_event = XAUUSD_15:30 − XAUUSD_13:55
gold_next = next close − decision-day close
```

Use returns as well as dollar changes if the gold price level changed a lot across the sample. A 20-dollar move is a different percent move at 1,800 dollars and at 3,800 dollars.

```text
gold_event_return = XAUUSD_15:30 / XAUUSD_13:55 − 1
```

## Estimation, kept simple

For a first pass:

1. Plot each meeting’s gold event return in time order. Look for one or two meetings that dominate.
2. Report median and mean, and the share of meetings with a positive gold event return.
3. Split by path label. Report the count in each group. A group of four meetings is a comment, not a finding.
4. Split by pre-meeting MOVE regime, again with counts.
5. Check the dollar and the 2-year yield in the same windows. If gold rose while the dollar rose, flag the meeting.

A t-test or a regression can come later. With a small sample, the plot and the medians are the result. If you run a regression, state the equation, the sample, and the standard-error method. Do not report a coefficient without the count.

## Look-ahead and leakage

These errors make a study look better than it is:

- Using the decision-day MOVE close as if it were known at 1:55 p.m.
- Labelling the path surprise with information from the next day’s commentary
- Choosing window times after seeing which window produced the hoped-for gold move
- Dropping meetings because the reaction “was noise,” after seeing the reaction
- Mixing spot and futures without a note, or changing source in the middle of the sample

Freeze the clock times, the path rule, and the exclusion rule in a short protocol. Then fill the table.

## From description to a prediction note

A Fed prediction for the next meeting is a separate document. It should state:

- The current target range
- The priced probabilities, with time and source
- The data that changed those probabilities since the last meeting
- A cut, hold, or hike call, or an explicit “no call,” with the path scenario
- What would falsify the call before the statement

Gold and MOVE belong in the scenario section: how gold has behaved in similar path surprises, with the sample limits attached. A scenario is not an order.

## Check

1. Why report the median gold reaction as well as the mean?
2. Name two look-ahead errors in an FOMC gold study.
3. Why are percent returns useful when the sample spans very different gold price levels?
4. What belongs in a prediction note that does not belong in the event-study table?

Write the answers in the practice log.
