# Second test: shorter trains

**Result: 7 moving freight-length trains and 4 passenger-length trains.** An exact number of trains per day cannot be worked out from these images.

| File | What it is |
| --- | --- |
| `SHORT_TRAIN_RULES.md` | The rules, written before the test was run on Algeria |
| `SHORT_TRAIN_RESULTS.md` | What was found, the limits, and what did not go to plan |
| `short_trains_found.csv` | The 11 trains |

Columns in `short_trains_found.csv`:

| Column | Meaning |
| --- | --- |
| `date` | Date of the satellite image, taken at about 11:00 UTC |
| `km_from_bechar` | Distance along the track from Béchar station |
| `length_m`, `speed_kmh` | Measured from the image. Good to a few tens of meters and about 5 to 11 km/h |
| `type_by_length` | Freight or passenger, judged only by length |
| `blind_votes_of_4` | How many of the 4 blind Claude reviewers called it a train |

## Two things to know

- **The rules were not public before the test.** They were written first, but uploaded together with the results. The rules file says the first test's results were "already published". That was wrong: they were finished, but uploaded at the same time.
- **The count does not rest on the blind votes.** The reviewers fell short of the pass mark in rule 8. It rests on a motion check that was added later. The results page explains this.
