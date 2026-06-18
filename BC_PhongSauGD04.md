# BÁO CÁO HIỆN TRẠNG PHÒNG MARKETING–SALES OPC SAU GĐ4

> **Ngày:** 2026-06-18
> **Người báo cáo:** LinhAn — Chief Marketing & Sales Orchestrator
> **Trạng thái:** GĐ0–GĐ4 hoàn thành. Sẵn sàng GĐ5.

---

## 1. TIẾN ĐỘ TỔNG THỂ

| Giai đoạn | Tên | Trạng thái | Files | Ngày |
|:---------:|-----|:----------:|:-----:|------|
| **GĐ0** | Audit mục tiêu & tài sản hiện có | ✅ | 1 | 2026-06-18 |
| **GĐ1** | Thiết kế Agent Organization | ✅ | 12 | 2026-06-18 |
| **GĐ2** | Tạo Agent Role Specifications | ✅ | 29 | 2026-06-18 |
| **GĐ3** | Tìm và Audit Skill | ✅ | 16 | 2026-06-18 |
| **GĐ4** | Import, Customize & Build Skill | ✅ | 28 | 2026-06-18 |
| **GĐ5** | Nạp Knowledge & kết nối Tool | ⏳ | — | — |
| **GĐ6** | Đào tạo & đánh giá Agent | ⏳ | — | — |
| **GĐ7** | Thiết lập CRM, repo & workflow | ⏳ | — | — |
| **GĐ8** | Chạy Staging | ⏳ | — | — |
| **GĐ9** | Production & vận hành | ⏳ | — | — |

> **Tổng file đã tạo:** 86 files (`.md` + `.yaml`)
> **Link docs:** https://files.dinhvanhung.com/docs/LinhAn/PhongMarketingSales/

---

## 2. CƠ CẤU PHÒNG

```
Hùng AAI
Owner – Chiến lược – Phê duyệt
        │
        ▼
LinhAn
Chief Marketing & Sales Orchestrator
        │
 ┌──────┼────────┬─────────┬──────────┐
 ▼      ▼        ▼         ▼          ▼
AlexH   ThaoTran NguyenP  VyVy       NguyenNga
Growth  Content  CRM/      SalesOps   Customer
Strat.  Ops      RevOps               Success
        │
        ▼
NguyenLinh
Web – CRM – Automation – Integration
```

| Agent | Tên | Vai trò | MUST skills |
|-------|-----|---------|:-----------:|
| **AlexHormozi** | GrowthStrategist | Chiến lược tăng trưởng, offer, funnel | 10 (3 shared) |
| **ThaoTran** | ContentOps | Sản xuất nội dung đa kênh | 6 (3 shared) |
| **NguyenPhuoc** | CRMRevOps | CRM, pipeline, dữ liệu, analytics | 8 (2 shared) |
| **VyVy** | SalesOps | Qualification, follow-up, bán hàng | 6 (4 shared) |
| **NguyenNga** | CustomerSuccess | Onboarding, retention, chăm sóc KH | 7 (1 shared) |
| **NguyenLinh** | Tech Lead | Web, CRM, automation, integration | 1 (espocrm-mcp-minimal) |

---

## 3. SKILL INVENTORY — 27 SKILLS

### 3.1 Phase 4.1 — Foundation (Layer 0) — 5 skills

| # | Skill | Loại | Agent | Dòng |
|---|-------|:----:|-------|:----:|
| F1 | **vietnam-market-localization** | BUILD | AlexHormozi | 418 |
| F2 | **hormozi-value-equation** | BUILD | AlexH, ThaoT, VyVy | 333 |
| F3 | **content-compliance** | BUILD | ThaoTran | 296 |
| F4 | **data-governance** | CUSTOMIZE | NguyenPhuoc | 335 |
| F5 | **ethical-selling** | BUILD | VyVy | 424 |

### 3.2 Phase 4.2 — Strategy (Layer 1-2) — 5 skills

| # | Skill | Loại | Agent | Dòng |
|---|-------|:----:|-------|:----:|
| S1 | **market-research** | BUILD | AlexHormozi | 398 |
| S2 | **icp-persona-design** | BUILD | AlexHormozi | 497 |
| S3 | **positioning** | BUILD | AlexHormozi | 359 |
| S4 | **hormozi-offer-design** | BUILD | AlexH, VyVy | 473 |
| S5 | **funnel-pipeline-design** | BUILD | AlexH, NguyenP | 515 |

### 3.3 Phase 4.3 — Production (Layer 3) — 4 skills

| # | Skill | Loại | Agent | Dòng |
|---|-------|:----:|-------|:----:|
| P1 | **content-strategy** | CUSTOMIZE | ThaoTran | 326 |
| P2 | **direct-response-copywriting** | CUSTOMIZE | ThaoTran | 614 |
| P3 | **hormozi-lead-magnet** | BUILD | AlexH, ThaoT | 416 |
| P4 | **lead-magnet-production** | CUSTOMIZE | ThaoTran | 782 |

### 3.4 Phase 4.4 — Operations (Layer 4) — 7 skills

| # | Skill | Loại | Agent | Dòng |
|---|-------|:----:|-------|:----:|
| O1 | **crm-data-modeling** | BUILD | NguyenPhuoc | 398 |
| O2 | **espocrm-mcp-minimal** | BUILD | NguyenLinh | 552 |
| O3 | **espocrm-operations** | BUILD | NguyenPhuoc | 752 |
| O4 | **lead-scoring** | CUSTOMIZE | NguyenPhuoc | 413 |
| O5 | **lead-qualification** | CUSTOMIZE | VyVy | 444 |
| O6 | **hormozi-sales-framework** | BUILD | AlexH, VyVy | 473 |
| O7 | **consultative-selling** | CUSTOMIZE | VyVy | 495 |

### 3.5 Phase 4.5 — Analytics + CS (Layer 5-6) — 6 skills

| # | Skill | Loại | Agent | Dòng |
|---|-------|:----:|-------|:----:|
| A1 | **hormozi-growth-metrics** | BUILD | AlexH, NguyenP | 570 |
| A2 | **funnel-analytics** | CUSTOMIZE | NguyenPhuoc | 679 |
| A3 | **customer-health-scoring** | CUSTOMIZE | NguyenNga | 402 |
| A4 | **hormozi-customer-ascension** | BUILD | AlexH, NguyenNga | 329 |
| A5 | **customer-onboarding** | CUSTOMIZE | NguyenNga | 631 |
| A6 | **retention** | CUSTOMIZE | NguyenNga | 486 |

---

### 3.6 Tổng kết Skill

| Chỉ số | Giá trị |
|--------|:------:|
| Tổng số skill | **27** |
| BUILD | 16 (59%) |
| CUSTOMIZE | 11 (41%) |
| Tổng dòng code skill | **~12,800** |
| Hormozi skills | 8/8 |
| Agent coverage | 6/6 agent |

---

## 4. SKILL MAP THEO AGENT

```
AlexHormozi (10):
  vietnam-market-localization  market-research
  icp-persona-design           positioning
  hormozi-value-equation       hormozi-offer-design
  hormozi-lead-magnet          hormozi-sales-framework
  hormozi-growth-metrics       hormozi-customer-ascension

ThaoTran (6):
  content-compliance           content-strategy
  direct-response-copywriting  lead-magnet-production
  hormozi-value-equation*      hormozi-lead-magnet*

NguyenPhuoc (8):
  data-governance              crm-data-modeling
  espocrm-operations           lead-scoring
  funnel-analytics             funnel-pipeline-design*
  hormozi-growth-metrics*      espocrm-mcp-minimal (spec)

VyVy (6):
  ethical-selling              lead-qualification
  consultative-selling         hormozi-sales-framework*
  hormozi-value-equation*      hormozi-offer-design*

NguyenNga (7):
  customer-health-scoring      customer-onboarding
  retention                    hormozi-customer-ascension*

NguyenLinh (1):
  espocrm-mcp-minimal (BUILD)

(*) = shared skill (mượn từ agent khác)
```

---

## 5. DELIVERABLE CHÍNH

| GĐ | File quan trọng | Link |
|:--:|-----------------|------|
| GĐ0 | AuditMarketingSales_GĐ0.md | `/docs/LinhAn/PhongMarketingSales/` |
| GĐ1 | AGENT_ORG_CHART.md + 5 ROLE_SPEC.md | `/docs/LinhAn/PhongMarketingSales/GD1/` |
| GĐ2 | AGENT_CARD.yaml x5 + contracts | `/docs/LinhAn/PhongMarketingSales/GD2/` |
| GĐ3 | SKILL_MASTER_REGISTRY.yaml (179KB) + 5 audit files | `/docs/LinhAn/PhongMarketingSales/GD3/` |
| GĐ4 | 27 SKILL.md files (~12,800 dòng) | `/docs/LinhAn/PhongMarketingSales/GD4/skills/` |

---

## 6. TRẠNG THÁI HIỆN TẠI

### Đã hoàn thành

- ✅ Tổ chức phòng OPC 6 agent (5 chuyên môn + 1 tech)
- ✅ Role Spec đầy đủ cho từng agent
- ✅ Skill registry 63 candidate đã audit
- ✅ 27 skill đã được import/customize/build
- ✅ 8/8 Hormozi skills đã Việt hóa
- ✅ Compliance gate (content-compliance + ethical-selling)
- ✅ CRM schema + operations spec (EspoCRM)
- ✅ Full funnel từ awareness → retention

### Chưa hoàn thành

- ❌ Chưa tạo Hermes profile cho 5 agent chuyên môn
- ❌ Chưa nạp Knowledge (brand, product, persona, case study)
- ❌ Chưa kết nối Tool (EspoCRM MCP chưa build, chưa tích hợp)
- ❌ Chưa đào tạo & đánh giá agent
- ❌ Chưa chạy staging test workflow thật
- ❌ Chưa deploy production

---

## 7. KẾ HOẠCH TIẾP THEO

### GĐ5 — Nạp Knowledge & Kết nối Tool

| Hạng mục | Mô tả | Ưu tiên |
|----------|-------|:------:|
| Brand Knowledge | Hồ sơ Hùng AAI, brand voice, triết lý | CRITICAL |
| Product Catalog | MQL5, OPC, Custom Bot — mô tả, giá, đối tượng | CRITICAL |
| Customer Personas | 4 B2C persona + 1 B2B từ icp-persona-design | HIGH |
| Case Studies | Học viên thành công, dự án tiêu biểu | HIGH |
| Compliance Docs | Luật CK, NĐ 156, disclaimer mẫu | HIGH |
| FAQ Database | 50+ câu hỏi thường gặp | MEDIUM |
| Tool: EspoCRM MCP | NguyenLinh build theo spec espocrm-mcp-minimal | CRITICAL |
| Tool: Web Search | Cấp cho agent cần research | MEDIUM |
| Tool: File System | Cấp workspace riêng cho từng agent | MEDIUM |

### GĐ6 — Đào tạo & Đánh giá Agent

- Tạo Hermes profile cho 5 agent
- Gán skill cho từng agent
- Chạy bài test đầu vào (7 tests/agent từ GĐ1)
- Fine-tune prompt & personality
- Certification

### GĐ7–GĐ9

- GĐ7: Thiết lập CRM thật (EspoCRM), repo, workflow automation
- GĐ8: Chạy staging với dữ liệu mẫu, test workflow đa agent
- GĐ9: Production deployment, monitoring, KPI tracking

---

## 8. RỦI RO & LƯU Ý

| Rủi ro | Mức độ | Mô tả |
|--------|:------:|-------|
| EspoCRM chưa có | **HIGH** | Chưa có CRM thật → chưa test được workflow CRM |
| Agent chưa tồn tại | **HIGH** | 5 agent chuyên môn chưa được tạo Hermes profile |
| zaphod-black/EspoMCP | ĐÃ XỬ LÝ | DEFERRED — LICENSE_MISSING. PA: NguyenLinh build |
| Skill chưa test thực tế | **MEDIUM** | 27 skill mới chỉ là file, chưa chạy thử với agent |
| Knowledge gap | **MEDIUM** | Chưa có CSDL knowledge → agent dùng skill không có context |

---

## 9. KẾT LUẬN

> **GĐ0–GĐ4 đã hoàn thành. Phòng Marketing–Sales OPC đã có:**
>
> - Cơ cấu 6 agent rõ ràng
> - 27 skill được xây dựng (~12,800 dòng)
> - 8 Hormozi skills Việt hóa
> - Compliance gate đầy đủ
> - CRM schema + operations spec
>
> **Sẵn sàng chuyển sang GĐ5: Nạp Knowledge & Kết nối Tool.**

---

*BC_PhongSauGD04 v1.0 — LinhAn — 2026-06-18*
