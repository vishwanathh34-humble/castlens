#!/usr/bin/env bash
set -euo pipefail
: "${IDEA:?Set IDEA to the IntelliJ IDEA installation}"
: "${1:?Pass an absolute path to the authorized GRID checkout}"
cd "$(dirname "$0")"
export JAVA_HOME="$IDEA/jbr"
export KOTLIN_HOME="$IDEA/plugins/Kotlin/kotlinc"
export PATH="$KOTLIN_HOME/bin:$JAVA_HOME/bin:$PATH"
umask 077
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
python test_extract.py
python cohorts.py "$1" "$work"
kotlinc Summarize.kt -include-runtime -d "$work/selector.jar"
java -jar "$work/selector.jar" "$work/all.tsv" > "$work/allout.tsv"
python reference.py "$work/all.tsv" > "$work/control.tsv"
javac -proc:none -cp "$IDEA/lib/*" -d "$work" Compare.java
java -cp "$work:$IDEA/lib/*" Compare "$work/control.tsv" "$work/allout.tsv"
kotlinc Inspect.kt -cp "$KOTLIN_HOME/lib/kotlin-compiler.jar" -d "$work/inspect.jar"
java -cp "$work/inspect.jar:$KOTLIN_HOME/lib/*" InspectKt Summarize.kt
python evaluate.py "$1/val/series.csv" "$work/all.tsv" "$work/allout.tsv" > "$work/scores.json"
python -c 'import json,sys; assert json.load(open(sys.argv[1]))==json.load(open("score.json")); print("Replayed metrics match")' "$work/scores.json"
python test_browser.py "$work/allout.tsv"
python test_coach.py
