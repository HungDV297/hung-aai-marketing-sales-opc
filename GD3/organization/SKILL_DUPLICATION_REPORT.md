# SKILL DUPLICATION REPORT — Phòng Marketing-Sales OPC

> GĐ3 — Báo cáo phát hiện trùng lặp giữa các Skill Requirement
> Mục đích: Tối ưu hóa số lượng Skill, tránh xây dựng trùng

## Phương pháp phát hiện

1. So sánh tên skill requirement
2. Phân tích overlap về input/output
3. Đánh giá shared workflow
4. Khuyến nghị merge hoặc keep-separate

---

## Nhóm 1: Hormozi Skills dùng chung

| Skill | Dùng bởi | Loại overlap |
|-------|----------|-------------|
| hormozi-value-equation | AlexH(MUST), ThaoT(MUST), VyVy(MUST), NguyenN(SHOULD), NguyenP(OPT) | FULL — 5 agent |
| hormozi-growth-metrics | AlexH(MUST), NguyenP(MUST), ThaoT(SHOULD), VyVy(SHOULD), NguyenN(SHOULD) | FULL — 5 agent |
| hormozi-customer-ascension | AlexH(MUST), NguyenN(MUST), VyVy(SHOULD), NguyenP(SHOULD), ThaoT(OPT) | FULL — 5 agent |
| hormozi-offer-design | AlexH(MUST), VyVy(SHOULD), NguyenN(OPT) | PARTIAL |
| hormozi-lead-magnet | AlexH(MUST), ThaoT(MUST), NguyenP(SHOULD), VyVy(OPT) | PARTIAL |
| hormozi-core-four-leads | AlexH(MUST), ThaoT(SHOULD), NguyenP(SHOULD), VyVy(OPT) | PARTIAL |
| hormozi-sales-framework | AlexH(MUST), VyVy(MUST), NguyenN(SHOULD) | PARTIAL |
| hormozi-pricing | AlexH(MUST), VyVy(MUST), NguyenN(OPT) | PARTIAL |

**Khuyến nghị:** Không merge — các Hormozi skill phải là shared skill, mỗi agent dùng với scope riêng (STRATEGY / EXECUTION / METRICS). Lưu một bản master, agent gọi qua reference.

---

## Nhóm 2: Overlap chiến lược — AlexHormozi vs người khác

| Cặp skill | Overlap | Mức độ | Khuyến nghị |
|-----------|---------|--------|-------------|
| funnel-architecture (AlexH) vs pipeline-design (NguyenP) | Cả hai mô tả funnel/pipeline | **CAO** | **MERGE** thành 1 skill "funnel-pipeline-design" — AlexH thiết kế, NguyenP triển khai CRM |
| customer-journey (AlexH) vs customer-ascension (H7) | Journey map vs ascension ladder | **TRUNG BÌNH** | KEEP SEPARATE — journey là map, ascension là chiến lược upsell |
| campaign-planning (AlexH) vs content-strategy (ThaoT) | Campaign cần content | **TRUNG BÌNH** | KEEP SEPARATE — campaign là khung, content là execution |
| growth-experiment (AlexH) vs evidence-based-research (AlexH) | Cả hai liên quan đến experiment | **TRUNG BÌNH** | **MERGE** — evidence-based-research là nền của growth-experiment |

---

## Nhóm 3: Overlap nội dung — ThaoTran

| Cặp skill | Overlap | Mức độ | Khuyến nghị |
|-----------|---------|--------|-------------|
| social-content (T4) vs short-video-scripting (T5) | Video là 1 loại social content | **CAO** | KEEP SEPARATE — video scripting cần workflow riêng, social content là đa kênh |
| email-content (T6) vs direct-response-copywriting (T2) | Email dùng DR copywriting | **CAO** | KEEP SEPARATE — DR copywriting là skill nền, email-content là ứng dụng |
| content-repurposing (T7) vs lead-magnet-production (T8) | Repurpose có thể tạo lead magnet | **TRUNG BÌNH** | KEEP SEPARATE — repurpose là phân phối lại, LM production là tạo mới |

---

## Nhóm 4: Overlap CRM — NguyenPhuoc

| Cặp skill | Overlap | Mức độ | Khuyến nghị |
|-----------|---------|--------|-------------|
| lead-lifecycle (P3) vs lead-scoring (P4) | Lifecycle dùng scoring | **CAO** | KEEP SEPARATE — lifecycle là stage, scoring là điểm |
| funnel-analytics (P9) vs dashboard (P8) | Analytics hiển thị trên dashboard | **CAO** | KEEP SEPARATE — analytics là logic, dashboard là visualization |
| pipeline-design (P2) vs workflow-specification (P7) | Pipeline → workflow | **TRUNG BÌNH** | KEEP SEPARATE — pipeline là cấu trúc, workflow là automation |
| data-hygiene (P6) vs data-governance (P11) | Cả hai về chất lượng dữ liệu | **CAO** | **MERGE** — data-governance bao hàm hygiene |
| attribution (P5) vs funnel-analytics (P9) | Attribution là 1 phần của funnel analytics | **TRUNG BÌNH** | KEEP SEPARATE — attribution là phương pháp, analytics là tổng hợp |

---

## Nhóm 5: Overlap Sales — VyVy

| Cặp skill | Overlap | Mức độ | Khuyến nghị |
|-----------|---------|--------|-------------|
| discovery (V2) vs consultative-selling (V3) | Discovery là bước đầu của consultative | **CAO** | KEEP SEPARATE — discovery là phase, consultative là phong cách |
| follow-up (V5) vs crm-discipline (V7) | Follow-up cần CRM | **TRUNG BÌNH** | KEEP SEPARATE — follow-up là script, CRM discipline là thói quen |
| consultative-selling (V3) vs hormozi-sales-framework (H5) | Cả hai về bán hàng | **CAO** | KEEP SEPARATE — H5 là khung lý thuyết, V3 là thực hành |

---

## Nhóm 6: Overlap Customer Success — NguyenNga

| Cặp skill | Overlap | Mức độ | Khuyến nghị |
|-----------|---------|--------|-------------|
| churn-detection (N5) vs retention (N6) | Detection → retention action | **CAO** | KEEP SEPARATE — detect là phát hiện, retention là hành động |
| retention (N6) vs renewal (N7) | Retention dẫn đến renewal | **CAO** | KEEP SEPARATE — retention là duy trì, renewal là gia hạn |
| customer-health-scoring (N4) vs churn-detection (N5) | Health score → churn signal | **CAO** | KEEP SEPARATE — scoring là input, detection là output |
| customer-onboarding (N1) vs activation (N2) | Onboarding → activation | **TRUNG BÌNH** | KEEP SEPARATE — onboarding là quy trình, activation là milestone |
| voice-of-customer (N8) vs customer-education (N9) | Không overlap đáng kể | THẤP | KEEP SEPARATE |

---

## Nhóm 7: Overlap xuyên phòng ban

| Cặp skill | Agent | Overlap | Khuyến nghị |
|-----------|-------|---------|-------------|
| lead-scoring (P4) vs lead-qualification (V1) | NguyenP vs VyVy | **RẤT CAO** | **KEEP SEPARATE, contract rõ** — NguyenP tính điểm, VyVy dùng điểm để qualify |
| funnel-analytics (P9) vs growth-metrics (H8) | NguyenP vs AlexH | **RẤT CAO** | **KEEP SEPARATE, contract rõ** — NguyenP đo funnel, AlexH đo growth |
| crm-data-modeling (P1) vs espocrm-operations (P10) | NguyenP | **CAO** | **MERGE** — espocrm-operations là implementation của data-modeling |
| customer-journey (A5) vs customer-onboarding (N1) | AlexH vs NguyenN | **TRUNG BÌNH** | KEEP SEPARATE — AlexH thiết kế journey, NguyenN thực thi onboarding |

---

## Tổng kết MERGE proposals

| # | Merge | Thành | Lý do |
|---|-------|-------|-------|
| 1 | funnel-architecture + pipeline-design | **funnel-pipeline-design** | Cùng mô tả cấu trúc funnel, khác góc nhìn |
| 2 | growth-experiment + evidence-based-research | **growth-experiment** | Research là nền của experiment |
| 3 | data-hygiene + data-governance | **data-governance** | Governance bao hàm hygiene |
| 4 | crm-data-modeling + espocrm-operations | **espocrm-operations** | Operations là implementation |

**Sau merge: 53 requirement → 49 requirement (giảm 4)**

---

## Skill cần Contract rõ ràng

| Cặp | Contract cần định nghĩa |
|-----|------------------------|
| lead-scoring ↔ lead-qualification | NguyenP: output format score (0-100). VyVy: input format, threshold action |
| funnel-analytics ↔ growth-metrics | NguyenP: funnel metrics. AlexH: growth metrics (acquisition, activation, revenue, referral, retention) |
| customer-journey ↔ customer-onboarding | AlexH: journey map. NguyenN: onboarding checklist theo journey map |

---

*GĐ3 — Duplication Report v1.0 — LinhAn 2026-06-18*
