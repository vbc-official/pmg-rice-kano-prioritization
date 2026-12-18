# Feature Prioritization with RICE Scoring and Kano Model Classification (Sắp xếp ưu tiên tính năng bằng mô hình chấm điểm RICE và Kano)

> **Category / Danh mục:** Product Management & Agile | **Repository:** `vbc-official/pmg-rice-kano-prioritization` | **License:** MIT

- **EN:** Evaluates and ranks competing product initiatives objectively by combining quantitative RICE scoring (Reach, Impact, Confidence, Effort) with qualitative Kano Model classification to balance table-stakes fixes and differentiators.
- **VI:** **Sắp xếp ưu tiên tính năng bằng mô hình chấm điểm RICE và Kano** - Đánh giá và xếp hạng sáng kiến sản phẩm khách quan bằng cách kết hợp chấm điểm định lượng RICE (Reach, Impact, Confidence, Effort) với phân loại định tính Kano để cân bằng tính năng nền tảng và đột phá.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Feature Prioritization with RICE Scoring and Kano Model Classification** (**Sắp xếp ưu tiên tính năng bằng mô hình chấm điểm RICE và Kano**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Prioritizing a crowded quarterly roadmap or product backlog with competing stakeholder requests.
- Comparing high-effort strategic bets against quick-win usability improvements on a common scale.
- Preventing over-investment in flashy delighters while core must-be reliability issues erode retention.
- Explaining prioritization trade-offs transparently to leadership and go-to-market teams.

**Sample Prompts (EN / VI):**
- *"Use `pmg-rice-kano-prioritization` to execute Feature Prioritization with RICE Scoring and Kano Model Classification for my current project."*
- *"Áp dụng skill `pmg-rice-kano-prioritization` (Sắp xếp ưu tiên tính năng bằng mô hình chấm điểm RICE và Kano) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Feature Prioritization with RICE Scoring and Kano Model Classification."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Separate value estimation (Reach, Impact, Confidence) from cost estimation (Effort) to avoid biased gut-feel scoring.
- Penalize unvalidated assumptions using explicit Confidence percentages backed by evidence.
- Pair RICE with Kano categories (Must-Be, Performance, Attractive) so critical hygiene work is never starved by raw score math.
- Treat scores as decision aids to spark structured debate, not infallible mathematical truth.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Candidate Initiatives List** | Short descriptions of 5 to 30 proposed features, improvements, or bets to be compared. |
| **Reach Baseline & Time Window** | Estimated number of affected users or accounts within a fixed period (e.g., per quarter). |
| **Evidence & Confidence Basis** | Supporting data per item (analytics, interviews, prototypes) to assign 100%, 80%, or 50% confidence. |
| **T-Shirt or Person-Month Effort** | Rough engineering, design, and QA effort estimates in person-weeks or person-months. |

**Sample JSON Payload (`input.json`):**
```json
{
  "Candidate Initiatives List": "<Short descriptions of 5 to 30 proposed features,>",
  "Reach Baseline & Time Window": "<Estimated number of affected users or accounts w>",
  "Evidence & Confidence Basis": "<Supporting data per item (analytics, interviews,>",
  "T-Shirt or Person-Month Effort": "<Rough engineering, design, and QA effort estimat>"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Standardize Scales and Time Horizon
  - Lock a uniform Reach window (e.g., users impacted per quarter) and Effort unit (e.g., person-months across Eng + Design).
  - Publish the Impact scale anchors: 3 = Massive, 2 = High, 1 = Medium, 0.5 = Low, 0.25 = Minimal.

### Step 2: Score Reach, Impact, and Confidence
  - Estimate Reach from actual product telemetry or segment counts rather than total registered users.
  - Assign Confidence strictly by evidence tier: 100% (quant + qual + test), 80% (quant or qual), 50% (intuition/low evidence).

### Step 3: Compute RICE Scores and Rank
  - Calculate `RICE = (Reach * Impact * Confidence) / Effort` for every candidate item.
  - Sort descending and flag items with Confidence <= 50% that require discovery spikes before commitment.

### Step 4: Overlay Kano Model Classification
  - Tag each item as Must-Be (expected baseline; absence causes churn), Performance (more is better), or Attractive (unexpected delighter).
  - Identify any Must-Be gaps that scored low on Reach (e.g., enterprise compliance or billing bugs) and elevate them as non-negotiable hygiene.

### Step 5: Finalize Portfolio Allocation
  - Balance the final roadmap across Must-Be stability, Performance core growth, and Attractive differentiation (e.g., 50/30/20 split).
  - Document why top-excluded items were deferred so stakeholders see the exact assumptions behind each decision.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- RICE Formula: `RICE Score = (Reach * Impact * Confidence) / Effort` (Confidence expressed as decimal: 1.0, 0.8, 0.5).
- Evidence-Gated Confidence: Never assign 100% Confidence without both quantitative data and validated user testing or prototype feedback.
- Kano Must-Be Override: Critical Must-Be defects or compliance blockers bypass pure RICE ranking into a dedicated reliability/hygiene budget.
- Effort Floor: Use a minimum Effort of 0.25 person-months to prevent tiny tweaks from artificially dominating the top of the list.

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Inflating Impact to 3 and Confidence to 100% on pet projects to game the ranking.
- [!] Using total addressable users for Reach instead of the active segment that actually encounters the workflow.
- [!] Ignoring Kano Must-Be items until customer churn spikes because they lack 'exciting' Impact scores.
- [!] Treating a 10-point difference in RICE score as statistically meaningful when inputs are rough estimates.

### Verification Checklist
- [ ] Prioritized RICE + Kano scoring table with formulas, evidence notes, and ranked order.
- [ ] Portfolio balance summary showing allocation across Must-Be, Performance, and Attractive bets.
- [ ] Discovery spike list for high-Impact, low-Confidence (<= 50%) candidates.
- [ ] Stakeholder decision summary explaining top-selected and top-deferred initiatives.

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/pmg-rice-kano-prioritization.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\pmg-rice-kano-prioritization` (Windows) or `~/.gemini/config/plugins/pmg-rice-kano-prioritization` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/pmg-rice-kano-prioritization/` into `.agents/skills/pmg-rice-kano-prioritization` or `.claude/skills/pmg-rice-kano-prioritization`.

### Repository Layout / Cấu trúc tệp
```text
pmg-rice-kano-prioritization/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/pmg-rice-kano-prioritization/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
