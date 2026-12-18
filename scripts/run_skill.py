#!/usr/bin/env python3
"""Python runner and input validator for pmg-rice-kano-prioritization."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "253",
  "slug": "pmg-rice-kano-prioritization",
  "title": "Feature Prioritization with RICE Scoring and Kano Model Classification",
  "description": "Evaluates and ranks competing product initiatives objectively by combining quantitative RICE scoring (Reach, Impact, Confidence, Effort) with qualitative Kano Model classification to balance table-stakes fixes and differentiators.",
  "category": "Product Management & Agile",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Candidate Initiatives List",
      "detail": "Short descriptions of 5 to 30 proposed features, improvements, or bets to be compared."
    },
    {
      "field": "Reach Baseline & Time Window",
      "detail": "Estimated number of affected users or accounts within a fixed period (e.g., per quarter)."
    },
    {
      "field": "Evidence & Confidence Basis",
      "detail": "Supporting data per item (analytics, interviews, prototypes) to assign 100%, 80%, or 50% confidence."
    },
    {
      "field": "T-Shirt or Person-Month Effort",
      "detail": "Rough engineering, design, and QA effort estimates in person-weeks or person-months."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Standardize Scales and Time Horizon",
      "actions": [
        "Lock a uniform Reach window (e.g., users impacted per quarter) and Effort unit (e.g., person-months across Eng + Design).",
        "Publish the Impact scale anchors: 3 = Massive, 2 = High, 1 = Medium, 0.5 = Low, 0.25 = Minimal."
      ]
    },
    {
      "stepTitle": "Score Reach, Impact, and Confidence",
      "actions": [
        "Estimate Reach from actual product telemetry or segment counts rather than total registered users.",
        "Assign Confidence strictly by evidence tier: 100% (quant + qual + test), 80% (quant or qual), 50% (intuition/low evidence)."
      ]
    },
    {
      "stepTitle": "Compute RICE Scores and Rank",
      "actions": [
        "Calculate `RICE = (Reach * Impact * Confidence) / Effort` for every candidate item.",
        "Sort descending and flag items with Confidence <= 50% that require discovery spikes before commitment."
      ]
    },
    {
      "stepTitle": "Overlay Kano Model Classification",
      "actions": [
        "Tag each item as Must-Be (expected baseline; absence causes churn), Performance (more is better), or Attractive (unexpected delighter).",
        "Identify any Must-Be gaps that scored low on Reach (e.g., enterprise compliance or billing bugs) and elevate them as non-negotiable hygiene."
      ]
    },
    {
      "stepTitle": "Finalize Portfolio Allocation",
      "actions": [
        "Balance the final roadmap across Must-Be stability, Performance core growth, and Attractive differentiation (e.g., 50/30/20 split).",
        "Document why top-excluded items were deferred so stakeholders see the exact assumptions behind each decision."
      ]
    }
  ],
  "rules": [
    "RICE Formula: `RICE Score = (Reach * Impact * Confidence) / Effort` (Confidence expressed as decimal: 1.0, 0.8, 0.5).",
    "Evidence-Gated Confidence: Never assign 100% Confidence without both quantitative data and validated user testing or prototype feedback.",
    "Kano Must-Be Override: Critical Must-Be defects or compliance blockers bypass pure RICE ranking into a dedicated reliability/hygiene budget.",
    "Effort Floor: Use a minimum Effort of 0.25 person-months to prevent tiny tweaks from artificially dominating the top of the list."
  ],
  "pitfalls": [
    "Inflating Impact to 3 and Confidence to 100% on pet projects to game the ranking.",
    "Using total addressable users for Reach instead of the active segment that actually encounters the workflow.",
    "Ignoring Kano Must-Be items until customer churn spikes because they lack 'exciting' Impact scores.",
    "Treating a 10-point difference in RICE score as statistically meaningful when inputs are rough estimates."
  ],
  "checklist": [
    "Prioritized RICE + Kano scoring table with formulas, evidence notes, and ranked order.",
    "Portfolio balance summary showing allocation across Must-Be, Performance, and Attractive bets.",
    "Discovery spike list for high-Impact, low-Confidence (<= 50%) candidates.",
    "Stakeholder decision summary explaining top-selected and top-deferred initiatives."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
