# CastLens v4

Vishwanath Hiremath · Cloud9 × JetBrains · Category 1

CastLens helps a VALORANT coach choose two rounds to watch before practice. It skips a comparison when a second cast origin cannot be established.

[Results and limitations](EVIDENCE.md) · [JetBrains workflow story](AI_SHOWCASE.md) · [Data terms](NOTICE.md)

[Open CastLens](https://castlens.fast-moose-8588.chatgpt.site/) · [Read the workflow case study](https://castlens.fast-moose-8588.chatgpt.site/workflow.html)

## Try it in under two minutes

1. Open index.html in Chrome or Edge. The embedded examples run offline. In the Cloud9 GC Haven view, compare 42 casts with 30 distinct A2 rounds. Look at the matched comparison before changing practice.
2. Select FlyQuest Red and open Review. There is no confirmed alternative to B2 in the sample. Round six is no longer recommended.
3. With Review open, switch to SwimTrek Blue. Look for rounds 13 and 14 of series 2972931 in authorized footage. Compare the entry lane protected in each. Record your drill, leave the human checks empty until verified and export the brief. See example.txt for the recorded demonstration.
4. Open Impact and switch between Game Changers and VCT Americas. The benefit is locating two useful rounds. The difference between choosing a sector from all prior games and from the most recent game is small.
5. Replay uses the nine original Cloud9 GC series. Impact uses the two separate evaluation groups and stays fixed when local data changes. Scout, Review and Evidence reflect the selected filters. The offline examples are a curated subset. Local data accepts the v4 summary TSV generated below. Practice-lab.html retains the older optional exercise with synthetic utility and Operator observations.

The grid follows increasing GRID map X and decreasing Y in equal thirds. A2 and B3 are sector labels, unrelated to in-game site names. Each sector counts once per round. A round can count in multiple sectors. Do not interpret absence as proof. A VOD reference is a round number, not bundled match footage.

## Facilitate an independent trial

Use Coach-Trial.html separately. Pick two comparable previously unseen games and pre-label the cast origins, device positions and ambiguous rounds from authorized footage. Provide a neutral sector key and match identifiers. Do not use the worked examples in the demo. Give the analyst a working local v4 summary for the assisted game. Alternate which game receives help and which task comes first across reviewers. The form has four assignments and a random option. The facilitator sets up both task descriptions while the participant is away from the screen.

Count each opened round, including repeats. Mark the first candidate. Lock a placement observation and a drill in each condition. Export the unscored JSON. Have a second reviewer blinded to condition compare decisions against the labels. Report correct and missed exceptions, false placement claims, elapsed time and whether the drill changed. Keep slower and inconclusive trials. The timer includes switching windows. No answers are suggested by the form. Use anonymous task labels and download before closing. Neither trial nor app sends observations to a server.

## Reproduction

Only eligible participants should use the [Cloud9 organizer data](https://github.com/cloud9esports/stl-hackathon-2026-grid-starter) under its [data license](https://github.com/cloud9esports/stl-hackathon-2026-grid-starter/blob/main/LICENSE.md). The original index is val/series.csv. Obtain both the event and ability files it identifies for each series selected by cohorts.py. Keep the original folder structure. Do not commit raw, intermediate or licensed data.

The tested components used Python 3.12, zstandard 0.25.0, orjson 3.13.0, Playwright 1.62.0, Chromium 158, IntelliJ IDEA Community 2025.2.4, Kotlin 2.1.21 and JetBrains Runtime 21.0.8. The suite expects this edition of the IDEA libraries. Set IDEA to the directory containing lib, plugins and jbr. Under Bash, run the following from this directory.

    python -m pip install zstandard==0.25.0 orjson==3.13.0 playwright==1.62.0
    python -m playwright install chromium
    bash check.sh /absolute/path/to/authorized/checkout

The script writes intermediate files to a temporary private directory and removes them on exit. For accessibility checks, pass a local axe-core 4.14.1 axe.min.js path to python accessibility.py. For a local import, use the first commands in check.sh in a private directory, retaining allout.tsv. Do not publish that file. The experimental local Replay orders the original nine series by increasing ID, which agrees with their schedule. The broader Impact benchmark uses scheduled timestamps directly. Repeated completed maps within a series are outside the present summary key and should be reviewed if duplicate keys occur.

Tests validate mechanical behavior. The trial export is unscored until reviewed. After installing Playwright and Chromium, run `python test_matrix.py` from this directory to recheck the stored cohort totals and all 378 browser and brief combinations without downloading match data. Set CHROME_BIN to a local Chromium executable if needed. The 30 December retest used Chromium 133.0.6943.0.

Match data provided by GRID. Event feeds © GRID eSports GmbH and Riot Games, Inc. Ability supplements and index © 2026 Cloud9 Esports, Inc. VALORANT is a trademark of Riot Games, Inc. This project is not endorsed by Riot Games. Use the data examples only during the permitted hackathon period. The package grants no data rights.

## Reproduce the v3 comparison

Legacy-v3.kt is a frozen negative control. Do not use its references as coaching advice. To run the comparison with the same corrected inputs, run these lines after generating allout.tsv in check.sh, before the temporary directory is removed.

    kotlinc Legacy-v3.kt -include-runtime -d "$work/legacy.jar"
    java -jar "$work/legacy.jar" "$work/all.tsv" > "$work/legacy.tsv"
    python regression.py "$work/legacy.tsv" "$work/allout.tsv"

The custom inspection should exit with an error on Legacy-v3.kt and pass on Summarize.kt. Operate on the files separately. Consult NOTICE.md before sharing any example data.
