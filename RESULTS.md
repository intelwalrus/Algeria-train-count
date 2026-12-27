# Results: train count on the Béchar–Tindouf–Gara Djebilet railway

December 27, 2026. Analysis by Claude for @IntelWalrus.

## Result

**No long trains were seen on 174 clear passes**, February 1 to December 26, 2026.

"Long" means 1 km or more. Each pass covers only part of the line, typically about 180 of the 600 km that could be counted.

## The most important limit

This does not show that the line is empty. The state railway company, SNTF, said its ore trains in 2026 would have 34 wagons, with 170-wagon trains of about 2.2 km coming later. At the same length per wagon, a 34-wagon train is roughly 430 m long. This test counts only trains of 1 km or more, so it could not have counted them. The result fits what SNTF said it planned for 2026.

It also says nothing about trains at other hours. The satellite passes in the late morning.

## How much long-train traffic could have been missed

About one long train every 7 to 11 days, on average, at 55 to 35 km/h. If more than that had been running, spread evenly over day and night, there would have been at least a 95% chance of counting one.

Worked out from 36,693 km of track-views, each weighted by the share of artificial trains found in its section (87% overall), then by 90% for the blind review (both reviewers said yes to 18 of 20 real trains).

## How the count went

| Step | Number |
| --- | --- |
| Dark streaks of 1 km or more, whole line | 269 |
| In sections that failed the visibility check | 30 |
| Dropped: same place on the pass before or after (rule 5) | 133 |
| Sent to blind review | 106 |
| Called a train by both reviewers | 0 |

More than half of the 239 streaks in counted sections are from February. The likely reason is low winter sun lengthening shadows beside the track. February passes could also only be compared with later ones, because the study starts on February 1.

## The reviewers

Both passed rule 9, which needed 32 of 40.

| | Real Mauritanian trains called right | Empty Mauritanian track called right | Total |
| --- | --- | --- | --- |
| @IntelWalrus | 18 of 20 | 19 of 20 | 37 of 40 |
| Separate Claude session | 20 of 20 | 20 of 20 | 40 of 40 |

They agreed on 176 of 180 strips. The four disagreements:

| Strip | What it was | @IntelWalrus | Claude |
| --- | --- | --- | --- |
| 1 | Empty Mauritanian track | train | no train |
| 2 | Algerian candidate, December 5, km 246 to 247.3 | train | no train |
| 124 | Mauritanian train | no train | train |
| 169 | Mauritanian train | no train | train |

Strip 2 is the only Algerian strip either reviewer called a train. Under rule 8 it is not counted, because both had to say yes.

## False alarm check (rule 6)

The same rule on empty ground beside the track:

| Line | Streaks of 1 km or more | Streaks of 250 m to 1 km |
| --- | --- | --- |
| 200 m to one side | 4 | 90 |
| 150 m to one side | 12 | 76 |
| On the track | 239 | 207 |
| 150 m to the other side | 11 | 81 |
| 200 m to the other side | 10 | 85 |

The track gives far more streaks than empty ground does. Blind review found no long trains among them, so this check alone would have been misleading: the track itself darkens with the season. The shorter streaks are listed but not counted (rule 4). Some could be short trains. This test cannot tell.

## Things to know about the process

- The fingerprint of the sealed answer key was public at 11:41 a.m. Eastern on December 27. @IntelWalrus sent in answers at 11:49. The fingerprint of Claude's sealed review was given to @IntelWalrus before those answers, but was not on GitHub before them.
- The separate Claude session was started by the Claude that ran the search. It was told to use only the strips and the instructions.
- The search notes were written before the search but uploaded after it, before the review was sent in.

## Files

- `review_results.csv`: every strip, what it was, and both answers
- `answer_key.json`, `intelwalrus_review.txt`, `claude_review.txt`: the originals. The SHA-256 fingerprint of `answer_key.json` matches the one in `SEARCH_NOTES.md`. That of `claude_review.txt` is `10a416d5d27952f035cd7d89f99bc20be700f5708cf1ec4bac67da2a100383ae`
- `streaks_found.csv`: every streak the rule found on the track, including short and light-colored ones
- `false_alarm_check.csv`: the table above
- `passes.csv`: every pass that fully covered a section, and whether it was used or too hazy

## Sources for train length

- SNTF plans for 2026 (34 wagons, about 2,000 tonnes; later 170 wagons and 2.2 km): https://www.tsa-algerie.com/lalgerie-relie-tindouf-a-la-mediterranee-par-train/

Contains modified Copernicus Sentinel data 2022–2026.
