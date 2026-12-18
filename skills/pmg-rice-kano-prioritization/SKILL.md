---
name: pmg-rice-kano-prioritization
description: >-
  Use when: Prioritizing a crowded quarterly roadmap or product backlog with competing stakeholder requests. Evaluates and ranks competing product initiatives objectively by combining quantitative RICE scoring (Reach, Impact, Confidence, Effort) with qualitative Kano Model classification to balance table-stakes fixes and differentiators. Produces: Prioritized RICE + Kano scoring table with formulas, evidence notes, and ranked order. | Kích hoạt khi cần: Sắp xếp ưu tiên tính năng bằng mô hình chấm điểm RICE và Kano - Đánh giá và xếp hạng sáng kiến sản phẩm khách quan bằng cách kết hợp chấm điểm định lượng RICE (Reach, Impact, Confidence, Effort) với phân loại định tính Kano để cân bằng tính năng nền tảng và đột phá..
---

# Feature Prioritization with RICE Scoring and Kano Model Classification (Sắp xếp ưu tiên tính năng bằng mô hình chấm điểm RICE và Kano)

> **Language Rule / Quy tắc ngôn ngữ:** Respond in the user's language (English or Vietnamese) or bilingually when requested.
> **Category / Danh mục:** Product Management & Agile | **Repository:** `vbc-official/pmg-rice-kano-prioritization`
> **VI Summary:** Đánh giá và xếp hạng sáng kiến sản phẩm khách quan bằng cách kết hợp chấm điểm định lượng RICE (Reach, Impact, Confidence, Effort) với phân loại định tính Kano để cân bằng tính năng nền tảng và đột phá.

## 1. When to Use / Khi nào kích hoạt
- Prioritizing a crowded quarterly roadmap or product backlog with competing stakeholder requests.
- Comparing high-effort strategic bets against quick-win usability improvements on a common scale.
- Preventing over-investment in flashy delighters while core must-be reliability issues erode retention.
- Explaining prioritization trade-offs transparently to leadership and go-to-market teams.

## 2. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn
- Separate value estimation (Reach, Impact, Confidence) from cost estimation (Effort) to avoid biased gut-feel scoring.
- Penalize unvalidated assumptions using explicit Confidence percentages backed by evidence.
- Pair RICE with Kano categories (Must-Be, Performance, Attractive) so critical hygiene work is never starved by raw score math.
- Treat scores as decision aids to spark structured debate, not infallible mathematical truth.

## 3. Required Inputs / Dữ liệu đầu vào
| Input Field | Requirement & Format |
| :--- | :--- |
| **Candidate Initiatives List** | Short descriptions of 5 to 30 proposed features, improvements, or bets to be compared. |
| **Reach Baseline & Time Window** | Estimated number of affected users or accounts within a fixed period (e.g., per quarter). |
| **Evidence & Confidence Basis** | Supporting data per item (analytics, interviews, prototypes) to assign 100%, 80%, or 50% confidence. |
| **T-Shirt or Person-Month Effort** | Rough engineering, design, and QA effort estimates in person-weeks or person-months. |

## 4. Step-by-Step Workflow / Quy trình thực hiện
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

## 5. Rules, Formulas & Guardrails / Quy tắc kiểm soát
- RICE Formula: `RICE Score = (Reach * Impact * Confidence) / Effort` (Confidence expressed as decimal: 1.0, 0.8, 0.5).
- Evidence-Gated Confidence: Never assign 100% Confidence without both quantitative data and validated user testing or prototype feedback.
- Kano Must-Be Override: Critical Must-Be defects or compliance blockers bypass pure RICE ranking into a dedicated reliability/hygiene budget.
- Effort Floor: Use a minimum Effort of 0.25 person-months to prevent tiny tweaks from artificially dominating the top of the list.

## 6. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu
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
