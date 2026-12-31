# 02. Hike, hold, cut, and the path

This repository’s first analysis question is whether the Fed will cut, hold, or hike. The market question beside it is whether that outcome differs from the path already priced.

## Three decisions, and a fourth object

- **Hike:** the target range is raised, usually by 25 basis points. One basis point is 0.01 percentage point. A quarter-point move is 25 basis points.
- **Hold:** the target range is unchanged. Also called a pause.
- **Cut:** the target range is lowered.

The fourth object is the **path**: the sequence of future decisions the market or the dots imply. A hold with a hawkish path can tighten financial conditions. A hike with a path that removes later hikes can ease them.

## Where the priced path comes from

Before the meeting, record a timestamped snapshot of market-implied odds. CME FedWatch is a public tool built from fed funds futures. Futures prices imply probabilities for the upcoming meetings. The probabilities move during the day. Write the time.

Also record:

- The 2-year Treasury yield, which embeds the expected path over the next couple of years
- Fed funds futures or overnight-index-swap pricing for the next few meetings, if you have them
- The previous dot-plot median, if the coming meeting will update the dots

A probability of 80 percent for a hike means the hike is the base case. The 20 percent residual still matters. If the hike arrives, the surprise may sit in the projections and the press conference, not in the hike itself.

## Surprise, defined for this project

Define the policy surprise before the release, in writing.

| Pre-meeting base case | Outcome | First label |
| --- | --- | --- |
| Hike priced | Hike, path unchanged | In line |
| Hike priced | Hike, dots or Chair open the door to more firmness | Hawkish surprise |
| Hike priced | Hike, Chair or yields say the path is less firm than feared | Dovish surprise, even after a hike |
| Hold priced | Hold, statement drops a easing bias | Hawkish hold |
| Hold priced | Hold, statement adds that cuts are approaching | Dovish hold |
| Cut priced | Smaller cut than priced, or a hawkish cut | Hawkish surprise |
| Any base case | Decision differs from the priced decision | Decision surprise, then read the path |

“Hawkish” means a firmer expected path, or a higher rate for longer. “Dovish” means an easier expected path. Use the words only after you have named the comparison: versus the last meeting, or versus market pricing.

## A simple classification for the research table

For each meeting, store:

- `decision`: cut, hold, or hike
- `change_bp`: −25, 0, +25, or the actual size
- `priced_mode`: the outcome with the highest implied probability just before the statement
- `decision_surprise`: yes or no
- `path_revision`: hawkish, dovish, or little changed, from dots, statement, and Chair, judged with a written rule
- `vote` and `dissents`

The written rule for `path_revision` should be fixed before you score a sample of meetings. Example rule:

- Hawkish if the next-year median dot rises, or if the statement adds firming language and the 2-year yield is higher at 3:30 p.m. ET than at 1:55 p.m. ET
- Dovish if the next-year median dot falls, or if firming language is removed and the 2-year yield is lower at 3:30 p.m. ET
- Little changed otherwise

You can improve the rule. Do not change it in the middle of the sample without saying so.

## SEP meetings versus other meetings

On a projection day the path can jump at 2:00 p.m. because the dots arrive with the statement. On a non-projection day the statement and the Chair carry more of the path signal, and the dots are stale until the next projection meeting. Tag each meeting `sep = yes/no` before you compare reactions.

## Data between meetings

The priced path changes between meetings when CPI, PCE, payrolls, or growth data change the likely decision. A Fed prediction note should show the path on the day of the prediction, not only the last decision. A model that uses the decision alone will miss meetings where the market had already moved.

## Check

1. The market priced a hold, and the Fed holds, but the statement says further firming may be appropriate. What is the decision, and what is the path label?
2. Why can a fully priced hike still produce a dovish market reaction?
3. What timestamp problem appears if you record FedWatch odds the night before and call them the pre-meeting odds?
4. Why tag SEP meetings separately from other meetings?

Write the answers in the practice log.
