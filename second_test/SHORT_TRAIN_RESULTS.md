# Second test results: short trains

December 27, 2026. Analysis by Claude for @IntelWalrus. The rules are in SHORT_TRAIN_RULES.md.

## Result

**Trains are running, but an exact number cannot be determined from these images.**

| | Found in images | Official figure |
| --- | --- | --- |
| Freight-length trains (275 to 471 m) | 7 sightings. Roughly 0.3 to 0.8 trains a day, so one every 1 to 4 days. The 95% range at 50 km/h is 0.2 to 1.6 a day | About 1.5 a day in both directions together. This is our calculation from the plan of 500,000 tonnes in 2026 at about 2,000 tonnes a train |
| Passenger-length trains (141 to 170 m) | 4 sightings from Feb 11 to Mar 5, none after | One each way daily from Feb 1. Reported as night trains three times a week from June |

- If the freight plan was being met, about 14 to 27 sightings would be expected. We found 7. That points to fewer trains than planned.
- It is not proof. With the least favorable assumptions (fast trains and a low share found), about 10 would be expected, and 7 would not be unusual.
- The images cannot show cargo. A freight-length train may carry ore, other goods or nothing.
- We found no published count of trains or tonnage actually carried, so the comparison is with the plan.

## The trains

| Date | Km from Bechar | Length | Speed | Blind votes |
| --- | --- | --- | --- | --- |
| 2026-02-13 | 167.8 | 372 m | 68 km/h | 4 of 4 |
| 2026-04-22 | 688.6 | 373 m | 95 km/h | 4 of 4 |
| 2026-08-12 | 689.3 | 317 m | 92 km/h | 2 of 4 |
| 2026-08-20 | 895.1 | 471 m | 66 km/h | 3 of 4 |
| 2026-09-09 | 907.1 | 446 m | 50 km/h | 4 of 4 |
| 2026-09-29 | 412.7 | 323 m | 70 km/h | 4 of 4 |
| 2026-10-12 | 874.4 | 275 m | 60 km/h | 4 of 4 |
| 2026-02-11 | 605.3 | 160 m | 82 km/h | not reviewed |
| 2026-02-23 | 223.6 | 144 m | 89 km/h | not reviewed |
| 2026-03-03 | 678.6 | 170 m | 80 km/h | not reviewed |
| 2026-03-05 | 213.8 | 141 m | 57 km/h | not reviewed |

Lengths are good to a few tens of meters. Speed errors are about 5 to 11 km/h.

Two more bars may be stopped or slow trains and are not counted: May 22 (519 m) and November 8 (472 m).

## How we know they are trains

- Sentinel-2 records its colors up to one second apart. A moving train sits in a slightly different place in each color. All 11 do.
- Artificial trains that stand still, painted in the same places as the freight trains, measured close to 0 km/h.
- Each bar is absent from the typical picture of the 15 nearest dates.

## How the search did

- 640.6 km of track, 178 dates, 42,860 km of clear track looks.
- The computer made 7,168 candidates, cut to 478 by the rule in the plan.
- The computer step finds about 50% of moving freight trains as faint as the real ones. In Jordan, where the traffic was roughly known, the whole method found 26% overall. These two figures give the 0.3 to 0.8 range.

## What did not go to plan

1. **The blind reviewers failed our own rule.** Each needed 9 of the 11 Jordan trains. They got 8, 8, 6 and 8. They made no false calls on 60 empty stretches. By the rules as written, their votes alone do not give a valid count.
2. **The motion check was added afterwards**, when the candidates were already known. It is what the count now rests on. One freight train (August 12) had only 2 of 4 votes and is counted because it moves.
3. **The passenger trains were never in the blind review.** Three fell just under the raised limit, and February 11 well under it. They were picked by motion, shape and look, by the same Claude that ran the study.
4. The motion check does not work alone on the 7,168 weak candidates: 671 passed, but so did 567 when the color order was scrambled. That number was thrown out.
5. The files for three of the four review parts failed to build the first time. New reviewers judged rebuilt ones.
6. The reviewers knew the general goal of the project, but not the answers.

## Limits

- All images are from about noon (11:00 UTC). Night trains are not seen. The estimate assumes freight runs evenly day and night.
- No passenger trains after March 5 does not prove the day service stopped. The timetable may have changed, and trains are fainter under a high sun.
- About 310 km of the line, including stations and yards, was left out because trains cannot be seen reliably there.

## Sources

- Plan, wagons, tonnage: https://www.tsa-algerie.com/lalgerie-relie-tindouf-a-la-mediterranee-par-train/
- Passenger service, March and June, and no tonnage published (Le360 is a Moroccan outlet): https://fr.le360.ma/monde/gara-djebilet-bled-el-hadba-lalgerie-un-pays-ou-les-mines-se-creusent-en-conference-de-presse_6Z3IG4QACRAHPDWG2IUH2YFN7I/
- Contains modified Copernicus Sentinel data 2017 to 2026.
