# CastLens v4 | What changed for a coach

**Vishwanath Hiremath · Cloud9 × JetBrains · Category 1 · 30 December 2026**

## The decision

On Haven against SwimTrek Blue, start with series 2972931, rounds 13 and 14. Round 13 contains a pre-round Trapwire cast from grid sector A2. Round 14 contains a B3 cast and no observed A2 cast. Check whether the same entry lane was covered. If the footage supports that hypothesis, compare five normal entries and five with a utility clear. Record clean crossings. This is a proposed practice drill.

**Correction to v3.** Do not use FlyQuest Red round 6 as a confirmed exception. The feed lacks a verified pre-round cast elsewhere. The app now withholds that comparison. It distinguishes an unanswered question from evidence of an alternative.

## Potential impact

The evaluation applied the plan in PROTOCOL.md to 78 additional historical series containing 181 completed games. These series were separate from the nine original Cloud9 GC examples. One series, 2934571, had no member of the five-agent set on either map. It contributed no eligible samples. The analysis was retrospective, and the developer ran the tests.

We defined a case by team, map, ability and game. Of 306 defensive cases in the new cohorts, 163 had no prior game for that team, map and ability. Of the remaining 143, 122 had a matching cast and a different round with a verified alternative. The selector withheld the other 21. We checked both references against the extracted cast records outside the selector.

| Evaluation group | Cases with history | Supported pairs | Withheld | Sequential openings | Direct openings | Reduction |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| GC NA Split 1, 2026 | 108 | 89 | 19 | 361 | 178 | 50.7% |
| VCT Americas 2025 series involving Cloud9 | 35 | 33 | 2 | 125 | 66 | 47.2% |
| **Combined** | **143** | **122** | **21** | **486** | **244** | **49.8%** |

Sequential search opened defensive rounds from the start until it found both examples. Direct search opened the two indexed references. In 32 eligible cases these approaches tied, and in 90 the index required fewer openings. Opening only the first and last rounds found 51 pairs. The comparison assumes equivalent per-round access and excludes unmatched cases, setup time, failed footage access and the time to verify placements. It does not establish time saved, placement accuracy, or better match results.

### How good is the historical choice?

Each method nominates one grid sector per later game. A hit means the selected agent cast the specified utility from that sector before live play. All eligible rounds stay in the denominator, even with no cast.

| Method | Game Changers | VCT Americas | Total |
| --- | ---: | ---: | ---: |
| Same team, all prior games | 650/1,123 | 193/379 | 843/1,502 (56.1%) |
| Same team, most recent game | 642/1,123 | 195/379 | 837/1,502 (55.7%) |
| Other teams, earlier games | 574/1,123 | 163/379 | 737/1,502 (49.1%) |
| Fixed center B2 | 414/1,123 | 133/379 | 547/1,502 (36.4%) |

The full history method covered just six more rounds than the most recent game, and it trailed by two in VCT Americas. Other teams used a center fallback in 19 cases. Six sector ties were resolved in grid order. Rounds within a series are correlated. Do not present the small advantage as proof of predictive superiority. The stronger case for CastLens is finding auditable examples without treating silence as a tactical change.

## Technology and failure analysis

The combined engineering run included 87 series and 202 completed games. It counted 7,123 agent-round observations and 8,583 located casts. Five unresolved events remained visible in the audit. The importer removed 16 superseded observations during rewinds and 10 from uncompleted game IDs after rewind handling. In one Pearl game, the sequence reached round 15 and returned to 14 under the same game ID. The revised importer trims superseded rounds, then checks retained round IDs against completed game segments.

Kotlin and Python matched on 2,058 summary rows. Both used one importer. A corrupted control row caused IntelliJ Diff to fail. A custom Kotlin inspection flagged the old fallback. The broader same-game regression compared both selectors on the same corrected input across 343 defensive groups, using each group's own most frequent sector. The original offered 325 pairs. The revised selector offered 291 and withheld 34 unsupported suggestions. This separate regression includes development examples and selects the focal sector in the same game. Do not add its totals to the 143 historical cases.

## What the five judging criteria look like in the app

| Criterion | What judges can check | Film |
| --- | --- | --- |
| Technological Implementation | Inspect the round rollback rule, the negative-control inspection and 2,058 matching summaries. Both languages share the importer. | 01:45 |
| Design | Changing a filter updates the grid. The brief keeps unchecked placement questions visible. | 00:20 and 01:19 |
| Potential Impact | Compare 486 sequential with 244 direct openings for 122 supported pairs. See the Americas counterexample. | 01:26 |
| Quality of the Idea | The selector refuses a tempting but unsupported comparison, then provides a useful contrast for another team. | 00:48 and 01:03 |
| Presentation | Follow the working browser from filters to the downloaded brief, then inspect the independent review excerpt. | 00:20 through 02:15 |

## What the reviewer observed

The entrant confirmed that a separate reviewer completed both match exercises without outside assistance. In the CastLens condition on Lotus, the reviewer identified round 14 in B2 and round 13 in C2 for Cloud9 Game Changers. The recorded decision left final device placement inconclusive. That is a useful distinction for a coach deciding whether to schedule a drill. The two sectors tell the analyst where to look. Footage must establish what the device actually covered.

This is one reported two-task review. Only the Match B record was available for this check. There is no verified paired time difference or independently scored accuracy result. The review used a different game from the Haven demonstration. The four simulated assignment runs tested the form only.

## Recheck on 30 December 2026

The earlier engineering and cohort results above are retained from the saved validation run. This recheck used the bundled app, its summaries and the stored cohort counts. It did not ingest the licensed source archives again.

- Reconciled both cohorts, the combined totals and the 49.8% reduction using score.json.
- Compared all 42 demo summaries across nine sectors with the browser display and exported brief. All 378 checks passed. The app returned 95 pairs and withheld 283. These counts cover demo controls, separate from the historical study.
- Repeated two importer tests, the browser suite, 20 responsive layout checks and four simulated trial assignments. The Haven brief matched the stored example byte for byte.
- The 2 minute 23.4 second film uses Vishwanath Hiremath’s narration and a captured browser run with automated controls. The review excerpt at 02:03 comes from the separate Match B recording.

## What would establish time savings

Counterbalance two fresh games across reviewers. Have a second reviewer label the device placements from authorized footage without knowing the assigned condition. Log actual openings when they occur and compare elapsed time alongside correct, missed and inconclusive decisions. Report slower trials as well as improvements.
