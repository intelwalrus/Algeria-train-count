# Changes to the rules

## December 26, 2026: where the count starts

**Change:** the count will start at the junction north of Béchar (about 31.688 N, 2.149 W), not at Béchar station. The last 11.2 km into the station are left out.

**Why:** that stretch is shared with the older railway that connects Béchar to the rest of Algeria. A train seen there may have nothing to do with the new line.

**Effect:** about 938 km of the 949 km traced is left to search, before stations, sidings and yards are taken out under rule 2.

**When:** made while tracing the track, before the search began and before Claude opened any study-period image for it. (Earlier border mapping did use 2026 images near Tindouf, as the rules already say.) The track was traced only from images taken before February 1, 2026. @IntelWalrus spotted that the first trace stopped short of the station.

## December 27, 2026: track corrected, exclusions listed, details of rule 7 fixed

No study-period image had been opened for this project when these were written.

**Track corrected.** The line in the file uploaded on December 26 was 20 to 80 m off the railway at about 19 short spots, the largest at Hammaguir station. `algeria_railway_track.kml` replaces it.

**Exclusions (rule 2).** `exclusions.csv` lists 70 stretches, 297 km in all. That leaves 641 km to search. Yellow in the track file shows what is left out.

- Passing tracks are hard to tell from the main track in 10 m images. So every stretch at least 600 m long where the gravel looks wider than on the rest of the line is left out, plus 1 km either side.
- This leaves out too much on purpose. Official figures give 7 main stations and 28 passing stations on the line. Many of the 70 stretches are probably bridges, cuttings or bare rock.
- The automatic step found all five main stations between Béchar and Tindouf. Tindouf, the mine terminal and two possible passing tracks were added by eye.
- Some passing tracks may still be missed. If streaks turn up at the same spot on different days, that will be stated.

**Details of rule 7 (visibility check).** The rules did not say how dark the artificial trains should be or what a section is. Fixed now, before the check is run:

- `visibility_check.py` paints the trains. `artificial_trains.csv` holds 20 of them, each tuned to look as dark on Mauritania's line as one of the 20 real trains confirmed there. Trains fainter than those are not represented.
- On Mauritania's line the rule finds 92% of these trains at a length of 1 km (200 tries).
- The line is cut into 10 km sections, starting at the junction. Each gets 200 artificial trains, 1 km long, placed at random on the track that is not left out, on random usable passes from the study period.
- The check reports only the share found in each section. Nothing seen on the track itself is shown or saved.
- "Half the line" in the results table means half of the full 938 km, not half of what is left after exclusions. So at least 469 km has to pass.
