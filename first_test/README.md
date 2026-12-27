# First test: trains of 1 km or more

**Result: none seen on 174 clear passes.** This does not mean the line was empty. Ore trains planned for 2026 were about 430 m long, too short for this test to count. The [second test](../second_test) looked for those.

"Km" always means distance along the track from Béchar station.

## Read in this order

1. `RULES.md`: the rules, published before the search
2. `CHANGES_2.md`: both changes to the rules, with reasons
3. `SEARCH_NOTES.md`: small choices the rules left open
4. `RESULTS.md`: what was found, and the limits

## Data

| File | What it is | Columns |
| --- | --- | --- |
| `algeria_railway_track_2.kml` | The track that was searched. Opens in Google Earth. Yellow parts were left out | |
| `exclusions_1.csv` | The 70 stretches left out, such as stations and sidings | Start and end km, length, what it is, how it was found, coordinates |
| `visibility_results.csv` | How many artificial trains the rule found in each 10 km section | `counts_under_rule_7` is yes if at least 80% were found |
| `passes.csv` | Every satellite pass over each section | `used` says if it was clear enough |
| `streaks_found.csv` | Every streak the rule found on the track | `darkness_percent` is the difference from the ground beside it. `status` says what happened to the streak. `review_strip` is its number in the blind review |
| `false_alarm_check.csv` | The same rule on empty ground beside the track | Number of dark streaks by length |

## Blind review

| File | What it is |
| --- | --- |
| `review_results.csv` | All 180 strips, what each one was, and both answers |
| `answer_key.json` | The sealed answer key. Its SHA-256 fingerprint matches the one in `SEARCH_NOTES.md` |
| `intelwalrus_review.txt`, `claude_review.txt` | The original answers. T means train, N means no train |

## Test on Mauritania's ore railway

| File | What it is |
| --- | --- |
| `mauritania_test_passes.csv` | Every pass, and whether a train was confirmed |
| `mauritania_test_hits.csv` | The 26 streaks found, and why 6 were rejected |
| `artificial_trains_1.csv` | The 20 artificial trains, each copied from a real one. `share_of_pixel` sets how dark it is |

## Code

- `train_rule.py`: the detection rule, version 1.0
- `visibility_check.py`: paints artificial trains into images and counts how many the rule finds

These are the core steps. They need image strips prepared separately, so they do not run on their own.

## File names

Three files gained a number when they were uploaded. The code and older notes use the original names.

| Name in the notes and code | Name here |
| --- | --- |
| `artificial_trains.csv` | `artificial_trains_1.csv` |
| `exclusions.csv` | `exclusions_1.csv` |
| `algeria_railway_track.kml` (corrected version) | `algeria_railway_track_2.kml` |

`earlier_versions` holds files that were replaced. They are kept to show what changed.
