#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="253"
SKILL_SLUG="pmg-rice-kano-prioritization"
REPO_URL="https://github.com/vbc-official/pmg-rice-kano-prioritization.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Candidate Initiatives List" "Short descriptions of 5 to 30 proposed features, improvements, or bets to be compared."
  printf '  - %s: %s\n' "Reach Baseline & Time Window" "Estimated number of affected users or accounts within a fixed period (e.g., per quarter)."
  printf '  - %s: %s\n' "Evidence & Confidence Basis" "Supporting data per item (analytics, interviews, prototypes) to assign 100%, 80%, or 50% confidence."
  printf '  - %s: %s\n' "T-Shirt or Person-Month Effort" "Rough engineering, design, and QA effort estimates in person-weeks or person-months."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Prioritized RICE + Kano scoring table with formulas, evidence notes, and ranked order."
  printf '%s\n' "2. [ ] Portfolio balance summary showing allocation across Must-Be, Performance, and Attractive bets."
  printf '%s\n' "3. [ ] Discovery spike list for high-Impact, low-Confidence (<= 50%) candidates."
  printf '%s\n' "4. [ ] Stakeholder decision summary explaining top-selected and top-deferred initiatives."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
