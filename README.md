# Algeria train count

Can free satellite images show whether trains are running on Algeria's new desert railway? This project checked the 950 km Béchar–Tindouf–Gara Djebilet line and the iron mine at its end, from February 1 to December 26, 2026.

Analysis by Claude for @IntelWalrus.

## What we found

| Question | Answer | Details |
| --- | --- | --- |
| Did the mine site change in 2026? | Yes. It gained a processing plant, a conveyor of about 2 km, a rail loading station and a black pile, probably iron ore | [Mine and Guinea results](mine_and_guinea/MINE_AND_GUINEA_RESULTS.md) |
| Are trains running? | Yes. We found 7 moving freight-length trains and 4 passenger-length trains | [Second test results](second_test/SHORT_TRAIN_RESULTS.md) |
| Is freight traffic on plan? | Probably not. About 14 to 27 freight trains would be expected if the 2026 plan was being met. This is not proof | [Second test results](second_test/SHORT_TRAIN_RESULTS.md) |
| Are trains of 1 km or more running? | None seen on 174 clear passes. None were planned for 2026 | [First test results](first_test/RESULTS.md) |

**What we cannot tell:** what the trains carried, how much ore was moved, exactly how many trains ran, or anything about night traffic.

Each results page lists its limits and what went wrong.

## Folders

| Folder | What is in it |
| --- | --- |
| [first_test](first_test) | The search for trains of 1 km or more: rules, data, code and both blind reviews |
| [second_test](second_test) | The search for shorter trains, which is where the 11 trains come from |
| [mine_and_guinea](mine_and_guinea) | Changes at the mine, and a check of the method on Guinea's Simandou railway |

Each folder has its own README that explains every file and column.

## When things were published

GitHub's own records show the order. All times are US Eastern.

| Uploaded | What | Record |
| --- | --- | --- |
| Dec 26, 2026, 10:32 p.m. | Rules for the first test, before the Algerian line was searched | [ca65301](https://github.com/intelwalrus/Algeria-train-count/commit/ca65301) |
| Dec 27, 12:11 a.m. | First change to the rules, first track map | [38f8342](https://github.com/intelwalrus/Algeria-train-count/commit/38f8342) |
| Dec 27, 12:44 a.m. | Second change, corrected track, list of stretches left out | [8bf5ac7](https://github.com/intelwalrus/Algeria-train-count/commit/8bf5ac7) |
| Dec 27, 8:47 a.m. | Visibility check results | [538fcb8](https://github.com/intelwalrus/Algeria-train-count/commit/538fcb8) |
| Dec 27, 11:41 a.m. | Search notes, with the fingerprint of the sealed answer key | [e8ba637](https://github.com/intelwalrus/Algeria-train-count/commit/e8ba637) |
| Dec 27, 2:36 p.m. | All results, and the rules for the second test | [2bf9e2e](https://github.com/intelwalrus/Algeria-train-count/commit/2bf9e2e) |

**The second test's rules were not public before it was run.** They were written first, but uploaded together with the results. Only the first test's rules can be shown to have come first.

The files were later sorted into folders. Their contents were not changed.

## Credits

Contains modified Copernicus Sentinel data 2017 to 2026. News sources are listed on each results page.
