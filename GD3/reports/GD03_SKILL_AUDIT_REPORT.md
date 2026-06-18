# GD03 — SKILL AUDIT REPORT — Phòng Marketing-Sales OPC

> Ngày: 2026-06-18
> Phiên bản: 1.0.0
> Trạng thái: HOÀN THÀNH AUDIT

---

## 1. TỔNG QUAN

GĐ3 thực hiện tìm nguồn, audit, test và phân loại toàn bộ Skill requirement cho 5 agent phòng Marketing-Sales OPC.

| Chi so | Gia tri |
|--------|---------|
| Agent duoc audit | 5 |
| Tong Skill requirement (file GD3) | 53 |
| Tong actionable Skill candidate da audit | 63 (bao gom build-espocrm-mcp-minimal) |
| Skill duy nhat | 49 (sau merge 4 skill) |
| Nguon da khao sat | 25+ GitHub repos, Hermes skills, web sources |
| Thoi gian audit | ~25 phut (5 subagent song song) |
---

## 2. KẾT QUẢ PHÂN LOẠI

| Phan loai | So luong | Ty le |
|-----------|:--------:|:-----:|
| IMPORT-READY | 0 | 0% |
| CUSTOMIZE-REQUIRED | 32 | 50.8% of actionable candidates |
| BUILD-REQUIRED | 31 | 49.2% of actionable candidates |
| REJECTED | 0 | 0% |
| DEFERRED SOURCE | 1 | zaphod-black/EspoMCP, not counted in actionable skills |

### Nhận xét

- **Không có skill nào Import-ready** — mọi skill đều cần Việt hóa, thêm trading compliance, hoặc xây từ đầu.
- **Tỷ lệ BUILD cao (49.2%)** — phản ánh tính đặc thù của lĩnh vực Auto & AI Trading + thị trường Việt Nam.
- **Tỷ lệ CUSTOMIZE tốt (50.8%)** — có candidate chất lượng từ GitHub, chủ yếu giảm 60-70% effort so với BUILD.

---

## 3. CHI TIẾT THEO AGENT

### 3.1 AlexHormozi — GrowthStrategist

| File audit | `alex-hormozi/SKILL_AUDIT_ALEXHORMOZI.yaml` |
|------------|--------------------------------------------|

| Phân loại | Số lượng | Chi tiết |
|-----------|:--------:|----------|
| BUILD | 15 | 8 Hormozi + 7 Strategy (market-research, icp-persona, positioning, customer-journey, funnel-pipeline-design, campaign-planning, vietnam-market-localization) |
| CUSTOMIZE | 2 | competitor-intelligence, growth-experiment |
| IMPORT | 0 | — |

**Nguồn chính:** GrowthBook (⭐7K+, MIT) cho growth-experiment.

### 3.2 ThaoTran — ContentOps

| File audit | `thao-tran/SKILL_AUDIT_THAOTRAN.yaml` |
|------------|---------------------------------------|

| Phân loại | Số lượng | Chi tiết |
|-----------|:--------:|----------|
| BUILD | 4 | 2 Hormozi + brand-voice + content-compliance |
| CUSTOMIZE | 7 | content-strategy, direct-response-copywriting, social-content, short-video-scripting, email-content, content-repurposing, lead-magnet-production |
| IMPORT | 0 | — |

**Nguồn chính:** `coreyhaines31/marketingskills` (⭐33.9K, MIT) — 7/9 content skills.

### 3.3 NguyenPhuoc — CRMRevOps

| File audit | `nguyen-phuoc/SKILL_AUDIT_NGUYENPHUOC.yaml` |
|------------|---------------------------------------------|

| Phân loại | Số lượng | Chi tiết |
|-----------|:--------:|----------|
| BUILD | 4 | hormozi-growth-metrics, crm-data-modeling, espocrm-operations, **build-espocrm-mcp-minimal** |
| CUSTOMIZE | 9 | pipeline-design, lead-lifecycle, lead-scoring, attribution, data-hygiene, workflow-spec, dashboard, funnel-analytics, data-governance |
| IMPORT | 0 | — |
| ⏸️ DEFERRED (candidate) | 1 | `zaphod-black/EspoMCP` — LICENSE_MISSING |

**Nguồn chính:** `coreyhaines31/marketingskills/skills/revops` (MIT) — 8/12 skills. `zaphod-black/EspoMCP` (⭐44) → **DEFERRED** (README nói MIT nhưng file LICENSE không tồn tại). Giữ làm nguồn tham khảo kiến trúc, không triển khai. Sẽ mở issue hỏi maintainer. Phương án thay thế: **NguyenLinh xây `build-espocrm-mcp-minimal`** theo least privilege.

### 3.4 VyVy — SalesOps

| File audit | `vy-vy/SKILL_AUDIT_VYVY.yaml` |
|------------|-------------------------------|

| Phân loại | Số lượng | Chi tiết |
|-----------|:--------:|----------|
| BUILD | 5 | 3 Hormozi + crm-discipline + ethical-selling |
| CUSTOMIZE | 6 | lead-qualification, discovery, consultative-selling, objection-handling, follow-up, proposal-writing |
| IMPORT | 0 | — |

**Nguồn chính:** `fibonalabs/sales-playbook` (⭐450, MIT), `daveshap/Sales_Playbook` (⭐1,780, MIT), `alexanderjarvis/sales-objection-handling` (⭐320, MIT).

### 3.5 NguyenNga — CustomerSuccess

| File audit | `nguyen-nga/SKILL_AUDIT_NGUYENNGA.yaml` |
|------------|-----------------------------------------|

| Phân loại | Số lượng | Chi tiết |
|-----------|:--------:|----------|
| BUILD | 3 | hormozi-customer-ascension, voice-of-customer, customer-education |
| CUSTOMIZE | 8 | customer-onboarding, activation, support-triage, customer-health-scoring, churn-detection, retention, renewal, escalation-management |
| IMPORT | 0 | — |

**Nguồn chính:** `citizenjosh/customer-success-skills` (⭐10, REPlexus Community License) — 8/11 skills. `LukeJMadden/Veltrix-skills` (⭐1, MIT).

---

## 4. NGUỒN THAM KHẢO CHÍNH

| Nguồn | Stars | License | Skills cung cấp | Đánh giá |
|-------|:-----:|---------|-----------------|----------|
| **coreyhaines31/marketingskills** | 33.9K | MIT ✅ | 15+ content + revops | **GOLD** — nguồn chính cho ThaoTran + NguyenPhuoc |
| **GrowthBook/growthbook** | 7K+ | MIT ✅ | growth-experiment backend | **GOLD** — nền tảng experiment |
| **fibonalabs/sales-playbook** | 450 | MIT ✅ | qualification, follow-up, proposal | Tốt — BANT/MEDDIC |
| **daveshap/Sales_Playbook** | 1.78K | MIT ✅ | discovery, objection | Tốt |
| **alexanderjarvis/sales-objection-handling** | 320 | MIT ✅ | LAER framework | Tốt |
| **citizenjosh/customer-success-skills** | 10 | Proprietary ⚠️ | 8/11 CS skills | Tốt — cần check license kỹ |
| **zaphod-black/EspoMCP** | 44 | LICENSE_MISSING ❌ | EspoCRM MCP | ⏸️ **DEFERRED** — README nói MIT nhưng file LICENSE không tồn tại. Giữ làm tham khảo kiến trúc. Sẽ mở issue. |
| **HubSpot/sales-enablement** | 580 | Apache-2.0 ✅ | consultative methodology | Tham khảo |
| **build-espocrm-mcp-minimal** | — | Proprietary (Hùng AAI) | EspoCRM MCP least privilege | 🔨 **BUILD** — NguyenLinh xây dựng |

---

## 5. RỦI RO

### 5.1 Rủi ro bảo mật

| Rủi ro | Mức độ | Mô tả | Giải pháp |
|--------|:------:|-------|-----------|
| CRM data exposure | **CRITICAL** | EspoCRM chứa dữ liệu lead thật | Skill CRM phải sandbox, API key qua env |
| Prompt injection | **HIGH** | Content skill sinh nội dung public | Output sanitization + approval gate |
| API credential leak | **MEDIUM** | Một số skill cần gọi external API | Vault/secret manager |
| File system access | **LOW** | Skill content đọc/ghi file | Giới hạn working directory |

### 5.2 Rủi ro license

| Rủi ro | Mức độ | Mô tả | Giải pháp |
|--------|:------:|-------|-----------|
| citizenjosh license | **MEDIUM** | REPlexus Community License — yêu cầu share-back | Chấp nhận nếu chỉ internal use |
| zaphod-black/EspoMCP | **HIGH** | NO_LICENSE — không xác định được quyền sử dụng | Liên hệ author hoặc BUILD riêng |
| Hormozi framework | **MEDIUM** | Không sao chép nguyên văn tài liệu có bản quyền | Việt hóa + paraphrase + ghi nguồn cảm hứng |

---

## 6. DELIVERABLES GĐ3

| # | Deliverable | File | Trạng thái |
|---|-------------|------|:----------:|
| 1 | SKILL_MASTER_REGISTRY.yaml | `organization/SKILL_MASTER_REGISTRY.yaml` (176KB) | ✅ |
| 2 | SKILL_MATRIX.md | `organization/SKILL_MATRIX.md` (5.2KB) | ✅ |
| 3 | SKILL_DEPENDENCY_MAP.md | `organization/SKILL_DEPENDENCY_MAP.md` (8.2KB) | ✅ |
| 4 | SKILL_DUPLICATION_REPORT.md | `organization/SKILL_DUPLICATION_REPORT.md` (7.6KB) | ✅ |
| 5 | Audit AlexHormozi | `alex-hormozi/SKILL_AUDIT_ALEXHORMOZI.yaml` | ✅ |
| 6 | Audit ThaoTran | `thao-tran/SKILL_AUDIT_THAOTRAN.yaml` | ✅ |
| 7 | Audit NguyenPhuoc | `nguyen-phuoc/SKILL_AUDIT_NGUYENPHUOC.yaml` | ✅ |
| 8 | Audit VyVy | `vy-vy/SKILL_AUDIT_VYVY.yaml` | ✅ |
| 9 | Audit NguyenNga | `nguyen-nga/SKILL_AUDIT_NGUYENNGA.yaml` | ✅ |
| 10 | Import-ready list | `candidates/IMPORT_READY_SKILLS.md` | PASS |
| 11 | Customize-required list | `candidates/CUSTOMIZE_REQUIRED_SKILLS.md` | PASS |
| 12 | Build-required list | `candidates/BUILD_REQUIRED_SKILLS.md` | PASS |
| 13 | Rejected list | `candidates/REJECTED_SKILLS.md` | PASS |
| 14 | Deferred list | `candidates/DEFERRED_SKILLS.md` | PASS |
| 15 | GD03_SKILL_AUDIT_REPORT.md | `reports/GD03_SKILL_AUDIT_REPORT.md` | ✅ |
| 16 | GD03_ACCEPTANCE_REPORT.md | `reports/GD03_ACCEPTANCE_REPORT.md` | PASS |

---

## 7. KẾ HOẠCH TRIỂN KHAI GĐ4

Thứ tự ưu tiên dựa trên Dependency Map (Layer 0 → 6):

### Phase 4.1 — Foundation (Layer 0)
1. `vietnam-market-localization` (BUILD) — nền tảng cho mọi skill
2. `hormozi-value-equation` (BUILD) — gốc Hormozi
3. `content-compliance` (BUILD) — gate an toàn
4. `data-governance` (CUSTOMIZE) — nền tảng dữ liệu
5. `ethical-selling` (BUILD) — gate bán hàng

### Phase 4.2 — Core Strategy (Layer 1-2)
6. `market-research` (BUILD)
7. `icp-persona-design` (BUILD)
8. `positioning` (BUILD)
9. `hormozi-offer-design` (BUILD)
10. `funnel-pipeline-design` (BUILD)

### Phase 4.3 — Production (Layer 3)
11. `content-strategy` (CUSTOMIZE)
12. `direct-response-copywriting` (CUSTOMIZE)
13. `hormozi-lead-magnet` (BUILD)
14. `lead-magnet-production` (CUSTOMIZE)

### Phase 4.4 — Operations (Layer 4)
15. `crm-data-modeling` (BUILD)
16. `espocrm-operations` (BUILD)
17. `lead-scoring` (CUSTOMIZE)
18. `lead-qualification` (CUSTOMIZE)
19. `hormozi-sales-framework` (BUILD)
20. `consultative-selling` (CUSTOMIZE)

### Phase 4.5 — Analytics + CS (Layer 5-6)
21. `hormozi-growth-metrics` (BUILD)
22. `funnel-analytics` (CUSTOMIZE)
23. `customer-health-scoring` (CUSTOMIZE)
24. `hormozi-customer-ascension` (BUILD)
25. `customer-onboarding` (CUSTOMIZE)
26. `retention` (CUSTOMIZE)

---

*GĐ3 — Skill Audit Report v1.0 — LinhAn tổng hợp 2026-06-18*


---

*Candidate classification lists materialized in `candidates/` on 2026-06-18 for final GD3 closure.*


---

*Final GD3 closure check completed on 2026-06-18: classification lists materialized in `candidates/` and reports reconciled with current registry.*
