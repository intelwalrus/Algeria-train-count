# Counting trains on Algeria’s desert railway: the rules

Fixed on Dec 26, 2026, before any search of the Algerian line · @IntelWalrus, with analysis by Claude

**Question:** how often can long trains be seen on the 950 km Gara Djebilet–Tindouf–Béchar line in free satellite images from February 1 to December 26, 2026?

**Seen before these rules were set:** news reports about the project, including articles that compare satellite images of the mine’s rail terminal. Earlier border mapping by the same team used images of the Tindouf area. No one on this project has searched the line for trains.

## What the test on Mauritania’s railway showed

The method found 20 trains at least 1 km long on 17.8 km of track, in 245 usable passes from 2022 to 2026. Known ore traffic predicts about 17 to 26. The automatic rule flagged 26 streaks, and 6 were rejected by eye as cloud, cloud shadow or seasonal darkening.

The rule was tuned on these same images, so it may do worse elsewhere. Trains under 1 km could not be confirmed reliably.

## The rules

1. **Images.** Use every Sentinel-2 pass in the period listed as under 20% cloud. List every pass, including any dropped as too hazy.
2. **Track.** Trace the line before searching it. Leave out stations, sidings and yards, plus 1 km either side, and publish what was left out.
3. **Candidate.** A streak on the track at least 1 km long and, on average, at least 9% darker than the ground on both sides, compared with the 12 nearest passes. The exact settings are in `train_rule.py`, version 1.0.
4. **Kept separate.** Streaks of 250 m to 1 km, and light-colored streaks, are listed but never added to the count.
5. **Not moving.** A streak in the same place on two passes in a row is not counted.
6. **False alarm check.** Run the same rule on empty ground 150 m and 200 m to each side of the track, and publish the result.
7. **Visibility check.** Before the search, add artificial 1 km trains to the Algerian images. A section counts only if the rule finds at least 80% of them.
8. **Blind review.** Mix candidates in gray with Mauritanian trains and empty track, with no dates or places shown. @IntelWalrus and a fresh Claude session each judge them alone. A train counts only if both say yes. Publish every disagreement.
9. **Reviewer check.** Each reviewer must sort at least 80% of the Mauritanian strips correctly, or the result is inconclusive.
10. **Changes.** Any change after today is dated, explained and published. Results under the original rules are published too.

## What each result will mean

The result is published whichever way it comes out, with the data.

| Result | What will be said |
| --- | --- |
| One or more long trains | “Long trains were seen on X of N clear passes,” with a range for trains per day, assuming 35 to 55 km/h |
| None | “No long trains were seen on N clear passes,” with the most traffic that could have been missed |
| Under half the line passes rule 7, or rule 9 fails | “Inconclusive” |

## What this cannot show

- That no trains run: short trains, or trains colored like the ground, could be missed.
- What a train carries, or how many tons.
- Whether the mine or railway is a success or a failure. No such claim will be made.
- Traffic at other hours: the satellite passes only in the late morning.
