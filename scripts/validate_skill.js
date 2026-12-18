#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function renderFullPlaybook(payload) {
  const val = validateInput(payload || {});
  const out = [
    `# Playbook: [${SKILL_SPEC.id}] ${SKILL_SPEC.title}`,
    `Ready: ${val.ready} (${val.readinessPercent}%)`,
    "",
    "## Steps",
  ];
  SKILL_SPEC.workflowSteps.forEach((s, i) => {
    out.push(`${i + 1}. ${s.stepTitle}`);
    s.actions.forEach((a) => out.push(`   - ${a}`));
  });
  out.push("", "## Rules");
  SKILL_SPEC.rules.forEach((r) => out.push(`- ${r}`));
  return out.join("\n");
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
