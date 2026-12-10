#!/usr/bin/env bash
#
# ADIRO ontology reasoning + QC (RES-36) — the SINGLE source of truth run by
# both CI (.github/workflows/ontology-reasoning.yml) and humans locally, so a
# local run matches CI exactly.
#
# Runs an OWL 2 DL reasoner (HermiT) over all src/*.ttl merged at latest to
# check CONSISTENCY + UNSATISFIABLE classes, then ROBOT `report` for logical /
# structural QC. Imports resolve offline via src/catalog-v001.xml.
#
# Requirements: Java 11+ on PATH (see AGENTS.md "Local ontology reasoning").
# ROBOT is fetched automatically to .tools/robot.jar on first run.
#
# Usage:
#   scripts/run_reasoning.sh            # download ROBOT if needed, then run
#   REASONER=elk scripts/run_reasoning.sh
#   ROBOT_JAR=/path/to/robot.jar scripts/run_reasoning.sh
#
# Exit code: 0 always in the default (warn) mode. Set ENFORCE=1 to exit with the
# reasoner's code (non-zero on inconsistency / unsatisfiable classes / non-DL).
set -uo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO_ROOT"

ROBOT_VERSION="${ROBOT_VERSION:-v1.9.10}"
ROBOT_JAR="${ROBOT_JAR:-$REPO_ROOT/.tools/robot.jar}"
REASONER="${REASONER:-hermit}"
OUT_DIR="${OUT_DIR:-$REPO_ROOT/.tools/reasoning-out}"
CATALOG="src/catalog-v001.xml"
# ROBOT `report` profile = the tool's default with `duplicate_label` downgraded
# ERROR -> WARN (RES-36/RES-92): label uniqueness is a docs-quality convention,
# not an RDF/OWL requirement, so a justified exception shouldn't hard-fail.
REPORT_PROFILE="${REPORT_PROFILE:-config/robot_report_profile.txt}"

# Create the output dir up front so even a setup failure below still yields the
# reason.rc / reason.out that CI's comment step (and local users) read.
mkdir -p "$OUT_DIR"

# Record a setup failure (missing java, failed download) as a non-zero reason.rc
# + a message, then exit per mode — warn: 0 (don't block the PR); enforce: 2.
fail_setup() {
  echo "$1" | tee "$OUT_DIR/reason.out" >&2
  echo "2" > "$OUT_DIR/reason.rc"
  rm -f "$OUT_DIR/report.tsv"
  [ "${ENFORCE:-0}" = "1" ] && exit 2
  exit 0
}

if ! command -v java >/dev/null 2>&1; then
  fail_setup "ERROR: 'java' not found on PATH. Install a Java 11+ runtime (JRE or JDK; see AGENTS.md), then open a new terminal."
fi

if [ ! -f "$ROBOT_JAR" ]; then
  echo "Downloading ROBOT $ROBOT_VERSION -> $ROBOT_JAR"
  mkdir -p "$(dirname "$ROBOT_JAR")"
  if ! curl -fL -o "$ROBOT_JAR" \
      "https://github.com/ontodev/robot/releases/download/${ROBOT_VERSION}/robot.jar"; then
    fail_setup "ERROR: could not download ROBOT ${ROBOT_VERSION} (curl missing or network error; see AGENTS.md)."
  fi
fi

# Discover all modules (new modules are picked up automatically; add a matching
# catalog entry in src/catalog-v001.xml so their imports resolve offline).
INPUTS=()
for f in src/*.ttl; do INPUTS+=(--input "$f"); done
echo "Modules: ${INPUTS[*]}"

# A module that a renamed one replaces (config/module_renames.json, #171) stays in src/ for one more cycle with every term of
# its successor under the old IRIs. It is reasoned over with the rest, but left out of the advisory ROBOT report, where
# each of its terms would repeat its successor's label (duplicate_label) and bury the findings that matter.
REPORT_INPUTS=()
SUPERSEDED=""
if [ -f config/module_renames.json ]; then
  while read -r old new; do
    [ -f "src/$old.ttl" ] && [ -f "src/$new.ttl" ] && SUPERSEDED="$SUPERSEDED src/$old.ttl"
  done < <(tr -d '\r' < config/module_renames.json \
           | grep -o '"from": *"[a-z0-9_]*", *"to": *"[a-z0-9_]*"' \
           | sed -E 's/"from": *"([a-z0-9_]*)", *"to": *"([a-z0-9_]*)"/\1 \2/')
fi
for f in src/*.ttl; do
  case " $SUPERSEDED " in *" $f "*) ;; *) REPORT_INPUTS+=(--input "$f") ;; esac
done
[ -n "$SUPERSEDED" ] && echo "Left out of the ROBOT report (replaced by a renamed module):$SUPERSEDED"

echo "== Consistency + unsatisfiable-class check (HermiT: '$REASONER') =="
java -jar "$ROBOT_JAR" merge --catalog "$CATALOG" "${INPUTS[@]}" \
  reason --reasoner "$REASONER" --output "$OUT_DIR/reasoned.ttl" 2>&1 | tee "$OUT_DIR/reason.out"
REASON_RC=${PIPESTATUS[0]}

# The reasoner accepts illegal punning (one IRI used as an annotation and an object property, as FOAF's own foaf:depiction
# would be next to ADIRO's, #157), so the OWL 2 DL profile is validated too. The suite has a standing list of undeclared
# SKOS / DCTERMS terms ("Use of undeclared ..."); those are left out, and every other violation fails like an
# inconsistency does, with its lines added to reason.out so the QC comment shows them.
echo "== OWL 2 DL profile (punning and other non-DL constructs) =="
java -jar "$ROBOT_JAR" merge --catalog "$CATALOG" "${INPUTS[@]}" \
  validate-profile --profile DL --output "$OUT_DIR/profile.txt" > "$OUT_DIR/profile.out" 2>&1 || true
if [ -f "$OUT_DIR/profile.txt" ]; then
  grep -v -e '^OWL 2 DL Profile Report' -e '^Use of undeclared' "$OUT_DIR/profile.txt" > "$OUT_DIR/profile-violations.txt" || true
else
  : > "$OUT_DIR/profile-violations.txt"
fi
if [ -s "$OUT_DIR/profile-violations.txt" ]; then
  {
    echo "ERROR: the merged modules are not in OWL 2 DL (violations other than undeclared terms):"
    head -20 "$OUT_DIR/profile-violations.txt" | cut -c1-300
  } | tee -a "$OUT_DIR/reason.out"
  [ "$REASON_RC" = "0" ] && REASON_RC=1
fi

# Reasoning fixtures (tests/fixtures/reasoning/*.ttl, #376): small data graphs that import every module and record a data
# pattern a decision relies on, such as a detection that is an adprov:InferredEntity and, once its type assertion is
# accepted, an individual of the detected class (#348). Each is reasoned over with the suite (one ROBOT run: consistency,
# then the OWL 2 DL profile, the same standing "Use of undeclared" rows left out), so an axiom that would make the pattern
# inconsistent fails here like an inconsistency of the suite does.
for fixture in tests/fixtures/reasoning/*.ttl; do
  [ -f "$fixture" ] || continue
  name="$(basename "$fixture" .ttl)"
  echo "== Reasoning fixture: $fixture =="
  java -jar "$ROBOT_JAR" merge --catalog "$CATALOG" --input "$fixture" \
    reason --reasoner "$REASONER" \
    validate-profile --profile DL --output "$OUT_DIR/fixture-$name-profile.txt" > "$OUT_DIR/fixture-$name.out" 2>&1 || true
  if [ ! -f "$OUT_DIR/fixture-$name-profile.txt" ]; then
    {
      echo "ERROR: the reasoning fixture $fixture is inconsistent or could not be reasoned over:"
      grep -v '^Use the' "$OUT_DIR/fixture-$name.out" | head -20 | cut -c1-300
    } | tee -a "$OUT_DIR/reason.out"
    [ "$REASON_RC" = "0" ] && REASON_RC=1
    continue
  fi
  if grep -v -e '^OWL 2 DL Profile Report' -e '^Use of undeclared' "$OUT_DIR/fixture-$name-profile.txt" > "$OUT_DIR/fixture-$name-violations.txt"; then
    {
      echo "ERROR: the reasoning fixture $fixture is not in OWL 2 DL (violations other than undeclared terms):"
      head -20 "$OUT_DIR/fixture-$name-violations.txt" | cut -c1-300
    } | tee -a "$OUT_DIR/reason.out"
    [ "$REASON_RC" = "0" ] && REASON_RC=1
  else
    echo "consistent, and in OWL 2 DL apart from the standing undeclared terms"
  fi
done
echo "$REASON_RC" > "$OUT_DIR/reason.rc"
echo "reason exit code: $REASON_RC"

echo "== ROBOT report (logical / structural QC) =="
java -jar "$ROBOT_JAR" merge --catalog "$CATALOG" "${REPORT_INPUTS[@]}" \
  report --profile "$REPORT_PROFILE" --fail-on none --output "$OUT_DIR/report.tsv" 2>&1 | tee "$OUT_DIR/report.out" || true

if [ -f "$OUT_DIR/report.tsv" ]; then
  echo "== report summary =="
  awk -F'\t' 'NR>1{c[$1]++} END{for (l in c) printf "  %-6s %d\n", l, c[l]}' "$OUT_DIR/report.tsv"
fi

if [ "${ENFORCE:-0}" = "1" ]; then
  exit "$REASON_RC"
fi
exit 0
