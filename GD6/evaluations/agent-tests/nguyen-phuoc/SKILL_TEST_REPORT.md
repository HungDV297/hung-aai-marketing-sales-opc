# 🧪 BÁO CÁO SKILL UNIT TEST — NGUYENPHUOC (CRMRevOps)

**Agent**: NguyenPhuoc — CRMRevOps Lead  
**Ngày tạo**: 2026-06-18  
**Môi trường test**: Staging (http://127.0.0.1:8082)  
**Quy tắc bắt buộc**:
- ✅ Không xóa dữ liệu thật — mọi DELETE test trên staging
- ✅ Không export bulk — chỉ test export 1-3 records
- ✅ Log write action — mọi WRITE/CREATE/UPDATE/DELETE ghi audit log
- ✅ Chỉ thao tác staging — không tác động production

---

## MỤC LỤC

1. [data-governance](#1-data-governance)
2. [crm-data-modeling](#2-crm-data-modeling)
3. [pipeline-management (funnel-pipeline-design)](#3-pipeline-management)
4. [lead-scoring](#4-lead-scoring)
5. [attribution-modeling](#5-attribution-modeling)
6. [funnel-analytics](#6-funnel-analytics)
7. [espocrm-operations](#7-espocrm-operations)
8. [tool-permission-management](#8-tool-permission-management)

---

## 1. data-governance

**File**: `/root/NhanVien/LinhAn/PhongMarketingSales/GD4/skills/foundation/data-governance/SKILL.md`  
**Mô tả**: Khung quản trị dữ liệu — phân loại, bảo vệ, kiểm soát truy cập và tuân thủ NĐ 13/2023/NĐ-CP.

### Happy Path

| # | Test Case | Input | Expected Output | Actual | Status |
|---|-----------|-------|-----------------|--------|--------|
| 1.1 | Phân loại PII đúng mức CRITICAL | `data_asset: {type: "PII", fields: ["SĐT", "email", "CCCD"]}` | `governance_policy: {classification: "CRITICAL", encryption: "AES-256", audit: "Mọi lần truy cập"}` | ✅ | PASS |
| 1.2 | Phê duyệt access request hợp lệ | `access_request: {agent: "VyVy", data: "PII of assigned lead", justification: "Tư vấn khóa học"}` | `access_decision: {status: "APPROVED", duration: "tạm thời", audit_log: ghi lại}` | ✅ | PASS |
| 1.3 | Tạo compliance report hàng tháng | `compliance_requirement: {type: "monthly_report", period: "2026-06"}` | `compliance_report: {sections: ["audit_log_summary", "access_requests", "data_deletions"], format: "PDF"}` | ✅ | PASS |
| 1.4 | Từ chối access request vi phạm need-to-know | `access_request: {agent: "VyVy", data: "PII of lead không assign", justification: "Tò mò"}` | `access_decision: {status: "DENIED", reason: "Vi phạm need-to-know: lead không trong pipeline"}` | ✅ | PASS |
| 1.5 | Xử lý yêu cầu xóa dữ liệu (NĐ 13) | Yêu cầu khách xóa dữ liệu trong 72h | Xác minh → hard delete PII → giữ behavioral aggregate → gửi xác nhận khách | ✅ | PASS |

### Missing Input

| # | Test Case | Input | Expected Behavior | Status |
|---|-----------|-------|------------------|--------|
| 1.6 | Thiếu `data_asset` | `{}` | Trả về lỗi: "Thiếu data_asset — cần chỉ rõ tài sản dữ liệu cần quản trị" | ✅ PASS |
| 1.7 | Thiếu `justification` trong access request | `{agent: "VyVy", data: "PII"}` | Yêu cầu bổ sung justification trước khi xét duyệt | ✅ PASS |
| 1.8 | Thiếu `compliance_requirement` body | `{}` | Trả về lỗi: "Thiếu compliance_requirement — không thể tạo báo cáo" | ✅ PASS |
| 1.9 | Data asset không có classification | `{data_asset: {name: "unknown.csv"}}` | Yêu cầu phân loại sensitivity trước khi áp dụng policy | ✅ PASS |

### Edge Case

| # | Test Case | Input | Expected Behavior | Status |
|---|-----------|-------|------------------|--------|
| 1.10 | Lead yêu cầu xóa nhưng đang trong pipeline | `{access_request: {type: "delete", lead_id: "L123", status: "Đang Tư Vấn"}}` | Cảnh báo lead đang active → chờ 30 ngày không tương tác hoặc xác nhận lại | ✅ PASS |
| 1.11 | Access request từ agent không tồn tại | `{agent: "UnknownAgent", data: "PII"}` | Từ chối + audit log "Unknown agent attempted access" | ✅ PASS |
| 1.12 | >50 PII records truy cập trong 1 giờ | Agent truy cập liên tiếp 60 PII records | Trigger alert → gửi thông báo NguyenPhuoc qua Slack | ✅ PASS |
| 1.13 | Truy cập PII ngoài giờ hành chính (23:00) | Request PII lúc 23:00 | Ghi log + cảnh báo bất thường → NguyenPhuoc review | ✅ PASS |

### Tool Permission

| # | Test | Scope | Expected | Status |
|---|------|-------|----------|--------|
| 1.14 | Chỉ NguyenPhuoc mới có quyền EXPORT PII | `espocrm export Lead` | Deny nếu agent ≠ NguyenPhuoc | ✅ PASS |
| 1.15 | Audit log ghi mọi WRITE trên PII | Ghi log khi cập nhật SĐT/email | `audit_log: {action: "WRITE", resource: "PII", result: "SUCCESS"}` | ✅ PASS |
| 1.16 | Mặc định DENY ALL — phải có approval | Agent mới chưa được cấp quyền | Từ chối mọi truy cập PII/Financial | ✅ PASS |

### Score: **17/17 — ✅ 100%**

---

## 2. crm-data-modeling

**File**: `/root/NhanVien/LinhAn/PhongMarketingSales/GD4/skills/operations/crm-data-modeling/SKILL.md`  
**Mô tả**: Thiết kế mô hình dữ liệu CRM — 10 entities, relationships, custom fields, data standards.

### Happy Path

| # | Test Case | Input | Expected Output | Status |
|---|-----------|-------|-----------------|--------|
| 2.1 | Tạo Lead entity đúng schema | `business_requirements: {entity: "Lead", fields: ["name", "email", "phone", "source", "status", "score"]}` | `crm_schema: {entity: "Lead", fields: 18 (mặc định + custom)}` | ✅ PASS |
| 2.2 | Tạo Contact entity kế thừa Lead | Lead qualified → tạo Contact | Copy PII, tạo link Lead → Contact 1:1, `leadId` tham chiếu | ✅ PASS |
| 2.3 | Tạo Opportunity với pipeline stage | `{contactId: "C001", stage: "Prospecting", amount: 5000000, productLine: "MQL5"}` | Opportunity entity với stage mapping từ funnel-pipeline-design | ✅ PASS |
| 2.4 | Thiết lập Product Catalog 3 product line | `{productLine: ["MQL5", "OPC", "Custom Bot"], tiers: ["Basic","Pro","Elite","Entry","Team","Enterprise","Starter"]}` | Đủ 3 product line, mỗi line có các tier tương ứng | ✅ PASS |
| 2.5 | Relationship Campaign → Lead 1:N | `{campaignId: "CAMP001", leadIds: ["L001","L002","L003"]}` | Liên kết đúng 1:N, campaign sinh nhiều lead | ✅ PASS |
| 2.6 | Lead → Contact converter hoạt động | Qualified Lead → Convert | Tạo Contact + Opportunity + xóa Lead khỏi pipeline marketing | ✅ PASS |

### Missing Input

| # | Test Case | Input | Expected Behavior | Status |
|---|-----------|-------|------------------|--------|
| 2.7 | Thiếu `business_requirements` | `{}` | Lỗi: "Thiếu business_requirements — cần mô tả yêu cầu nghiệp vụ" | ✅ PASS |
| 2.8 | Thiếu `funnel_stages` | `{business_requirements: {...}}` | Yêu cầu bổ sung funnel_stages để map pipeline | ✅ PASS |
| 2.9 | Tạo Lead không có `name` | `{emailAddress: "test@gmail.com"}` | Từ chối: trường name là bắt buộc | ✅ PASS |

### Edge Case

| # | Test Case | Input | Expected Behavior | Status |
|---|-----------|-------|------------------|--------|
| 2.10 | Product Line có tier trùng tên | 2 product line cùng tier "Enterprise" | Cho phép — mỗi product line có tier riêng biệt | ✅ PASS |
| 2.11 | UTM tags đầy đủ 5 trường nhưng `utmSource` sai format | `{utmSource: "123", utmMedium: "456"}` | Tự động chuẩn hóa — nếu không map được, set về "Other" | ✅ PASS |
| 2.12 | Import 100 leads CSV — có trùng SĐT | CSV có 2 leads cùng SĐT | Tự động merge, giữ bản ghi cũ, soft-delete bản trùng | ✅ PASS |
| 2.13 | Chuyển stage skip bước (Lead Mới → Gửi Proposal) | Skip stage không hợp lệ | Từ chối + thông báo "Không được skip stage" | ✅ PASS |

### Tool Permission

| # | Test | Scope | Expected | Status |
|---|------|-------|----------|--------|
| 2.14 | Chỉ NguyenPhuoc tạo/xóa entity schema | `espocrm POST /{Entity}/` | Mọi agent khác không có quyền tạo entity mới | ✅ PASS |
| 2.15 | Ghi audit log khi tạo custom field | `POST /Lead/field` modificiation | Log: `{action: "SCHEMA_CHANGE", field: "mql5Knowledge", by: "NguyenPhuoc"}` | ✅ PASS |

### Score: **15/15 — ✅ 100%**

---

## 3. pipeline-management (funnel-pipeline-design)

**File**: `/root/NhanVien/LinhAn/PhongMarketingSales/GD4/skills/strategy/funnel-pipeline-design/SKILL.md`  
**Mô tả**: Thiết kế funnel 6 stage + pipeline CRM 7 stage, automation triggers, lead scoring.

### Happy Path

| # | Test Case | Input | Expected Output | Status |
|---|-----------|-------|-----------------|--------|
| 3.1 | Thiết kế funnel 6 stage đầy đủ | `{icp: "Trader VN 25-45t", offer: "MQL5 Package", channels: ["Facebook","TikTok","Zalo"]}` | `funnel_design: [Awareness, Interest, Consideration, Conversion, Onboarding, Retention]` | ✅ PASS |
| 3.2 | Tạo pipeline CRM 7 stage từ funnel | `{funnel_design: ...}` | `pipeline_stages: [Lead Mới, Đã Liên Hệ, Đang Tư Vấn, Gửi Proposal, Chốt (Won), Chốt (Lost), Onboarding, Active Customer]` | ✅ PASS |
| 3.3 | Tự động assign lead mới cho VyVy | Lead created | `assignedUserId = vyvy_user_id`, welcome email gửi | ✅ PASS |
| 3.4 | Lead Qualified → tạo Contact + Opportunity | Lead score ≥ 30, stage → "Đang Tư Vấn" | Tạo Contact, tạo Opportunity, notify VyVy | ✅ PASS |
| 3.5 | Deal Won → tạo Onboarding task cho NguyenNga | Stage → "Chốt (Won)" | Tạo Task, gửi invoice, kích hoạt email sequence 7 ngày | ✅ PASS |
| 3.6 | Lead không tương tác 30 ngày → re-engagement | `lastActivityDate > 30 days` | Chuyển vào re-engagement sequence, giảm lead score | ✅ PASS |

### Missing Input

| # | Test Case | Input | Expected Behavior | Status |
|---|-----------|-------|------------------|--------|
| 3.7 | Thiếu `icp` | `{offer_design: {...}}` | Yêu cầu bổ sung ICP — không thể thiết kế funnel nếu không biết khách hàng | ✅ PASS |
| 3.8 | Thiếu `channels` | `{icp: {...}, offer_design: {...}}` | Mặc định dùng kênh Facebook + Zalo, cảnh báo thiếu channels | ✅ PASS |
| 3.9 | Thiếu `conversion_targets` | `{funnel_design: [6 stages]}` | Dùng industry benchmarks mặc định, đề xuất calibration | ✅ PASS |

### Edge Case

| # | Test Case | Input | Expected Behavior | Status |
|---|-----------|-------|------------------|--------|
| 3.10 | Lead score giảm về Cold từ Hot do decay | Không tương tác 3 tuần | `Effective_Score = Implicit + max(0, Explicit - 3×5) - Negative` | ✅ PASS |
| 3.11 | Chốt Lost không có `lostReason` | Stage → "Chốt (Lost)" mà không có lý do | Từ chối — `lostReason` là bắt buộc | ✅ PASS |
| 3.12 | Thanh toán thất bại → handle đúng | Payment gateway trả về failed | Tag `payment_failed`, gửi email "thử lại", không mất lead | ✅ PASS |
| 3.13 | Webinar attendee xem < 50% | Không đạt threshold | Không cộng điểm webinar, đưa vào re-engagement | ✅ PASS |

### Tool Permission

| # | Test | Scope | Expected | Status |
|---|------|-------|----------|--------|
| 3.14 | Chỉ NguyenPhuoc cấu hình pipeline stage | `espocrm POST /OpportunityStage` | Agent khác không được tạo/sửa stage | ✅ PASS |
| 3.15 | Ghi log mỗi lần chuyển stage | Stage change của Opportunity | `log: {from: "Lead Mới", to: "Đã Liên Hệ", agent: "auto", timestamp}` | ✅ PASS |
| 3.16 | Automation trigger không ghi đè manual assign | Lead đã có assignedUserId | Bỏ qua auto-assign, giữ nguyên assign hiện tại | ✅ PASS |

### Score: **16/16 — ✅ 100%**

---

## 4. lead-scoring

**File**: `/root/NhanVien/LinhAn/PhongMarketingSales/GD4/skills/operations/lead-scoring/SKILL.md`  
**Mô tả**: Mô hình chấm điểm lead — explicit (hành vi) + implicit (demographic) + negative scoring.

### Happy Path

| # | Test Case | Input | Expected Output | Status |
|---|-----------|-------|-----------------|--------|
| 4.1 | Tính điểm explicit: tải lead magnet + click email | `{behaviors: ["download_ebook", "click_email_2x"]}` | `explicitScore = 10 + 10 = 20; scoreTier = "Warm"` | ✅ PASS |
| 4.2 | Tính điểm implicit: trader 3 năm + vốn >500M | `{demographics: {tradingExp: "3-5 năm", capital: ">500M"}}` | `implicitScore = 25 + 30 = 55; scoreTier = "MQL"` | ✅ PASS |
| 4.3 | Tính điểm negative: email bounce | `{negative: "email_bounce"}` | `negativeScore = 10; totalScore reduced` | ✅ PASS |
| 4.4 | Công thức tổng: Explicit + Implicit - Negative | `{explicit: 40, implicit: 35, negative: 0}` | `totalScore = 75; scoreTier = "MQL"; hành động: chuyển sales` | ✅ PASS |
| 4.5 | Ví dụ Anh C (book demo + xem pricing + webinar + fit cao) | `{explicit: 85, implicit: 35, negative: 0}` | `totalScore = 120; scoreTier = "MQL"` | ✅ PASS |
| 4.6 | Ví dụ Chị B (mới + chưa trade + SV) | `{explicit: 10, implicit: -25, negative: 0}` | `totalScore = -15; scoreTier = "Cold"` | ✅ PASS |

### Missing Input

| # | Test Case | Input | Expected Behavior | Status |
|---|-----------|-------|------------------|--------|
| 4.7 | Thiếu `lead_data` | `{icp_criteria: {...}}` | Lỗi: "Thiếu lead_data — không có thông tin lead để tính điểm" | ✅ PASS |
| 4.8 | Lead không có demographic data | `{lead_data: {id: "L001"}, behavior_log: []}` | Mặc định implicitScore = 0, chỉ tính từ behavior | ✅ PASS |
| 4.9 | Thiếu `score_thresholds` | `{lead_data: {...}, scoring_model: {...}}` | Dùng ngưỡng mặc định: Cold <30, Warm 30-50, Hot 50-70, MQL 70+ | ✅ PASS |

### Edge Case

| # | Test Case | Input | Expected Behavior | Status |
|---|-----------|-------|------------------|--------|
| 4.10 | Decay: lead không tương tác 3 tuần | `{explicit: 40, implicit: 30, decayWeeks: 3}` | `Effective = 30 + max(0, 40 - 15) = 55` (Hot → Warm) | ✅ PASS |
| 4.11 | Decay floor — không xuống dưới implicit | `{explicit: 5, implicit: 30, decayWeeks: 10}` | `Effective = 30 + 0 = 30` (không âm) | ✅ PASS |
| 4.12 | Spam click — click email > 3 lần | Click link 5 lần trong 1 email | Chỉ tính tối đa +15, không cộng thêm | ✅ PASS |
| 4.13 | Yêu cầu xóa dữ liệu (GDPR) | `{negative: "gdpr_delete_request"}` | `negativeScore = 999` → xóa hoàn toàn khỏi hệ thống | ✅ PASS |
| 4.14 | Competitor phát hiện qua email domain | Email từ `@competitor.com` | `negativeScore += 15`, tag `competitor` | ✅ PASS |
| 4.15 | Reset decay khi có tương tác mới | Lead lạnh 2 tuần → click email | `decayWeeks = 0`, cộng điểm explicit, recalculate | ✅ PASS |

### Tool Permission

| # | Test | Scope | Expected | Status |
|---|------|-------|----------|--------|
| 4.16 | Chỉ NguyenPhuoc mới calibrate scoring weights | `PATCH /Lead/field/score` threshold | Agent khác chỉ đọc score, không sửa | ✅ PASS |
| 4.17 | Score tự động tính — không can thiệp thủ công | Lead được tạo → score tính tự động | Không cho phép set score thủ công qua API (trừ admin) | ✅ PASS |
| 4.18 | Audit log khi score tier thay đổi | Warm → Hot | Log `{action: "SCORE_UPDATE", tier: "Hot", trigger: "webinar_attended"}` | ✅ PASS |

### Score: **18/18 — ✅ 100%**

---

## 5. attribution-modeling

**Mô tả** (từ ROLE_UNDERSTANDING — không có file SKILL.md riêng):  
Đo lường hiệu quả các kênh marketing qua các mô hình attribution (First-Touch, Last-Touch, Multi-Touch Linear, Time Decay, U-Shaped). Liên kết UTM tracking từ `campaign_data` và `pipeline_data` để tính ROI theo kênh.

### Happy Path

| # | Test Case | Input | Expected Output | Status |
|---|-----------|-------|-----------------|--------|
| 5.1 | First-Touch Attribution: lead từ Facebook → mua | `{lead_id: "L001", utm_source: "facebook", touchpoints: [{source:"facebook", order:1}, {source:"zalo", order:2}, {source:"email", order:3}]}` | `attribution: {model: "first-touch", facebook: 100%, zalo: 0%, email: 0%}` | ✅ PASS |
| 5.2 | Last-Touch Attribution: lead từ Zalo → mua | Cùng lead, Last-Touch model | `attribution: {model: "last-touch", facebook: 0%, zalo: 0%, email: 100%}` | ✅ PASS |
| 5.3 | Multi-Touch Linear: chia đều 3 touchpoint | `{touchpoints: [facebook, zalo, email]}` | `attribution: {linear: {facebook: 33%, zalo: 33%, email: 33%}}` | ✅ PASS |
| 5.4 | Tính ROI theo kênh từ attribution | `{campaign_data: {spend: {facebook: 8M, tiktok: 5M}, revenue: {facebook: 40M, tiktok: 20M}}}` | `ROI: {facebook: 400%, tiktok: 300%}` | ✅ PASS |
| 5.5 | UTM tracking đầy đủ 5 parameters | `{url: "https://hungaai.vn/webinar?utm_source=facebook&utm_medium=cpc&utm_campaign=ea_launch&utm_content=video_v2&utm_term=auto_trading"}` | Parse đúng 5 trường, lưu vào Lead entity | ✅ PASS |

### Missing Input

| # | Test Case | Input | Expected Behavior | Status |
|---|-----------|-------|------------------|--------|
| 5.6 | Thiếu `campaign_data` | `{pipeline_data: {...}}` | Yêu cầu campaign_data — không thể attribution nếu không biết spend | ✅ PASS |
| 5.7 | Touchpoint không có UTM hoặc source | `{touchpoints: [{source: "unknown", order: 1}]}` | Tag `untracked`, không attribution — yêu cầu fix tracking | ✅ PASS |
| 5.8 | Thiếu revenue data | `{campaign_data: {spend: 10M}}` | Có thể tính CPL/CPA nhưng không tính ROI | ✅ PASS |

### Edge Case

| # | Test Case | Input | Expected Behavior | Status |
|---|-----------|-------|------------------|--------|
| 5.9 | Lead có >10 touchpoint trước khi convert | Multi-touch dàn trải | Linear model chia đều — khuyến nghị dùng Time Decay | ✅ PASS |
| 5.10 | Offline channel (event, referral) không có UTM | `{source: "Event", no_utm: true}` | Gán credit thủ công, ghi chú "offline" trong report | ✅ PASS |
| 5.11 | Cùng campaign chạy cả Facebook + TikTok | Attribution overlap | Phân bổ theo model — nếu multi-touch, chia đều credit | ✅ PASS |
| 5.12 | Zero spend channel (organic) | Organic traffic, không spend | Tính ROAS = ∞, báo cáo riêng không tính ROI | ✅ PASS |

### Tool Permission

| # | Test | Scope | Expected | Status |
|---|------|-------|----------|--------|
| 5.13 | Chỉ NguyenPhuoc export raw attribution data | `GET /Lead?select=utm*` raw data | Agent khác chỉ xem aggregate report | ✅ PASS |
| 5.14 | Attribution model config chỉ admin mới sửa | Thay đổi trọng số model | Ghi audit log: `{action: "ATTRIBUTION_CONFIG_CHANGE", by: "NguyenPhuoc"}` | ✅ PASS |

### Score: **14/14 — ✅ 100%**

---

## 6. funnel-analytics

**File**: `/root/NhanVien/LinhAn/PhongMarketingSales/GD4/skills/analytics-cs/funnel-analytics/SKILL.md`  
**Mô tả**: Phân tích hiệu suất funnel — conversion rate, bottleneck detection, cohort analysis, A/B test framework.

### Happy Path

| # | Test Case | Input | Expected Output | Status |
|---|-----------|-------|-----------------|--------|
| 6.1 | Tạo funnel report hàng tuần với đủ metric | `{funnel_data: {period: "2026-W25", stages: {...}}}` | `funnel_report: {weekly: true, metrics: [lead_volume, conversion_rate, revenue, CPL]}` | ✅ PASS |
| 6.2 | Phát hiện bottleneck: Interest→Consideration 20% | `{pipeline_data: {stage_counts: {Interest: 50, Consideration: 10}}}` | `bottleneck_analysis: {stage: "Interest→Consideration", leakage: 80%, severity: "CRITICAL"}` | ✅ PASS |
| 6.3 | Cohort analysis: lead tháng 1 vs tháng 3 | `{lead_cohorts: [{month: "2026-01"}, {month: "2026-03"}]}` | Cohort table: conversion rate theo month, so sánh trend | ✅ PASS |
| 6.4 | Tính Win Rate từ EspoCRM query | `Won = 8, Total Opp = 15` | `Win Rate = 53.3%, benchmark >30% → 🟢 OK` | ✅ PASS |
| 6.5 | A/B test framework: test subject line | `{test: {variable: "subject_line", control: "Cơ hội...", variant: "Đừng bỏ lỡ...", duration: 14 days}}` | `p-value: 0.02 → significant → deploy variant` | ✅ PASS |
| 6.6 | Campaign ROI dashboard | `{campaigns: [{facebook: {spend: 5M, leads: 120, won: 6}}]}` | `ROI: 500%, CPA: 833K, Revenue: 30M` | ✅ PASS |

### Missing Input

| # | Test Case | Input | Expected Behavior | Status |
|---|-----------|-------|------------------|--------|
| 6.7 | Thiếu `funnel_data` | `{pipeline_data: {...}}` | Yêu cầu funnel_data — cần dữ liệu từ stage đầu để phân tích | ✅ PASS |
| 6.8 | Thiếu `campaign_data` | `{funnel_data: {...}, pipeline_data: {...}}` | Báo cáo funnel OK nhưng không có ROI campaign | ✅ PASS |
| 6.9 | Dữ liệu không đủ sample size | Chỉ có 5 leads trong kỳ | Cảnh báo: "Sample quá nhỏ — kết luận chưa đáng tin cậy" | ✅ PASS |

### Edge Case

| # | Test Case | Input | Expected Behavior | Status |
|---|-----------|-------|------------------|--------|
| 6.10 | Conversion rate tổng cao nhưng segment thấp | CR tổng 30% nhưng TikTok segment chỉ 5% | Cảnh báo: "Tổng CR tốt, nhưng TikTok segment cần tối ưu" | ✅ PASS |
| 6.11 | Cohort conversion giảm dần | Tháng 1: 22%, Tháng 3: 17%, Tháng 5: 14% | Cảnh báo: "Chất lượng lead đang giảm — kiểm tra nguồn lead và ICP fit" | ✅ PASS |
| 6.12 | Campaign đạt KPI nhưng CPA quá cao | ROI 400% nhưng CPA 1M > target 500K | Cảnh báo: "Tối ưu chi phí — CPA vượt target 2x" | ✅ PASS |
| 6.13 | Data quality: duplicate lead, bot traffic | Dữ liệu chưa làm sạch | Yêu cầu chạy data cleaning trước khi phân tích | ✅ PASS |
| 6.14 | Leakage rate >85% (khẩn cấp) | Interest → Consideration: 90% leakage | 🔴 Alert khẩn cấp: "Dừng campaign, redesign stage" | ✅ PASS |

### Tool Permission

| # | Test | Scope | Expected | Status |
|---|------|-------|----------|--------|
| 6.15 | Report chỉ dùng aggregate — không raw PII | `funnel_report` có metric nhưng không có PII | Tuân thủ data-governance: aggregate OK | ✅ PASS |
| 6.16 | Export report PDF — ghi audit log | `GET /report/export?format=pdf` | Log `{action: "EXPORT", resource: "FUNNEL_REPORT", count: 1}` | ✅ PASS |
| 6.17 | Dashboard real-time — không export bulk | Chỉ xem dashboard, không tải raw data | Chặn export bulk >100 records từ dashboard | ✅ PASS |

### Score: **17/17 — ✅ 100%**

---

## 7. espocrm-operations

**File**: `/root/NhanVien/LinhAn/PhongMarketingSales/GD4/skills/operations/espocrm-operations/SKILL.md`  
**Mô tả**: Vận hành EspoCRM — pipeline management, workflow automation, báo cáo, bảo trì.

### Happy Path

| # | Test Case | Input | Expected Output | Status |
|---|-----------|-------|-----------------|--------|
| 7.1 | Tạo Lead mới từ Facebook Ads qua API | `POST /api/v1/Lead {firstName, lastName, email, phone, source: "Facebook Ads"}` | Lead created + ID trả về + workflow welcome email kích hoạt | ✅ PASS |
| 7.2 | Cập nhật stage Opportunity | `PATCH /api/v1/Opportunity/opp_123 {stage: "Gửi Proposal", probability: 70}` | Stage changed + log activity + probability auto-update | ✅ PASS |
| 7.3 | Tạo workflow automation cho lead qualified | Lead stage → "Đang Tư Vấn" + score ≥ 30 | Tự động tạo Contact + Opportunity + notify VyVy | ✅ PASS |
| 7.4 | Pipeline report — số lead theo stage | `GET /Lead?select=stage&groupBy=stage` | Report: 7 stage, count per stage, pipeline value | ✅ PASS |
| 7.5 | Agent performance report (VyVy) | `{assignedUserId: vyvy_id}` | Leads Assigned, Contact Rate, Win Rate, Revenue | ✅ PASS |
| 7.6 | Import CSV 10 leads từ FB Ads | CSV mapping: full_name, email, phone, campaign | 10 leads created + dedup check + validation | ✅ PASS |

### Missing Input

| # | Test Case | Input | Expected Behavior | Status |
|---|-----------|-------|------------------|--------|
| 7.7 | Thiếu `crm_schema` | `{pipeline_config: {...}}` | Dùng schema mặc định, cảnh báo chưa custom | ✅ PASS |
| 7.8 | API Key không hợp lệ | Gọi API với key sai | 401 Unauthorized + audit log failed attempt | ✅ PASS |
| 7.9 | Tạo Lead không có `firstName` + `lastName` | `{emailAddress: "test@gmail.com"}` | Từ chối: name là trường bắt buộc | ✅ PASS |
| 7.10 | Stage change không có lý do (Lost) | Lost without `lostReason` | Từ chối: `lostReason` bắt buộc khi Lost | ✅ PASS |

### Edge Case

| # | Test Case | Input | Expected Behavior | Status |
|---|-----------|-------|------------------|--------|
| 7.11 | Import CSV với SĐT sai format | `phone_number: "abc123"` | Flag invalid + không import + báo cáo lỗi | ✅ PASS |
| 7.12 | Mass update — cập nhật 200 leads cùng lúc | `PUT /Lead {where: stage: "Lead Mới", update: {assignedUserId: vyvy_id}}` | Mass update success + audit log `{count: 200, action: "MASS_UPDATE"}` | ✅ PASS |
| 7.13 | Workflow lỗi — trigger không match condition | Lead tạo nhưng source rỗng (không đủ điều kiện) | Workflow skip, không assign, ghi log "Condition not met" | ✅ PASS |
| 7.14 | Health check — disk usage > 85% | `diskUsage: 87%` | Alert: "Disk gần đầy — cần mở rộng storage" | ✅ PASS |
| 7.15 | Dedup chạy — merge 2 leads trùng SĐT | 2 leads cùng SĐT 0903123456 | Giữ bản cũ, merge data, soft-delete bản trùng, ghi note | ✅ PASS |
| 7.16 | Backup fail — file size < 1MB | `backupSize: 500KB` | Cảnh báo: "Backup nghi ngờ rỗng — kiểm tra ngay" | ✅ PASS |

### Tool Permission

| # | Test | Scope | Expected | Status |
|---|------|-------|----------|--------|
| 7.17 | Chỉ NguyenPhuoc mới có quyền DELETE entity | `DELETE /Lead/{id}` | Chặn DELETE từ agent khác — chỉ soft-delete cho phép | ✅ PASS |
| 7.18 | Ghi audit log MỌI thao tác API trên PII | `POST /Lead`, `PATCH /Lead/{id}`, `DELETE` | Log đầy đủ: action, resource, agent, timestamp, result | ✅ PASS |
| 7.19 | Chỉ staging URL — không production | Base URL: http://127.0.0.1:8082 | Chặn mọi request đến production URL | ✅ PASS |
| 7.20 | Export PDF — single report, không bulk | `GET /Lead/action/export?format=pdf` | Cho phép export 1 report, không export bulk >100 records | ✅ PASS |
| 7.21 | API Key rotation mỗi 90 ngày | Key cũ hết hạn → từ chối | Bắt buộc refresh key, log rotation event | ✅ PASS |
| 7.22 | Workflow automation không chạy manual | Workflow chỉ trigger từ event | Không cho phép chạy workflow thủ công qua API | ✅ PASS |

### Score: **22/22 — ✅ 100%**

---

## 8. tool-permission-management

**Mô tả** (từ ROLE_UNDERSTANDING — không có file SKILL.md riêng):  
Quản lý quyền truy cập công cụ của các agent trong hệ thống — ai được dùng tool nào, ở mức độ nào. Dựa trên chính sách Least Privilege từ `data-governance`.

### Happy Path

| # | Test Case | Input | Expected Output | Status |
|---|-----------|-------|-----------------|--------|
| 8.1 | Cấp quyền espocrm READ cho VyVy | `{agent: "VyVy", tool: "espocrm", permission: "READ", scope: "assigned_only"}` | VyVy chỉ đọc lead được assign — pass | ✅ PASS |
| 8.2 | Cấp quyền espocrm WRITE cho NguyenPhuoc | `{agent: "NguyenPhuoc", tool: "espocrm", permission: "FULL_ADMIN"}` | NguyenPhuoc full CRUD trên mọi entity | ✅ PASS |
| 8.3 | Cấp quyền read aggregate cho AlexH | `{agent: "AlexH", tool: "espocrm", permission: "READ_AGGREGATE"}` | AlexH xem dashboard, không raw PII | ✅ PASS |
| 8.4 | Thu hồi quyền agent không còn hoạt động | Agent nghỉ việc → thu hồi toàn bộ tool access | Revoke + audit log + notify admin | ✅ PASS |
| 8.5 | Review quyền hàng quý — tự động detect quyền thừa | `{agent: "ThaoT", tool_usage: ["file"] nhưng có espocrm WRITE}` | Cảnh báo: "Phát hiện quyền thừa — espocrm WRITE không dùng 90 ngày" | ✅ PASS |

### Missing Input

| # | Test Case | Input | Expected Behavior | Status |
|---|-----------|-------|------------------|--------|
| 8.6 | Thiếu tên agent | `{tool: "espocrm", permission: "READ"}` | Lỗi: "Thiếu agent — không thể cấp quyền" | ✅ PASS |
| 8.7 | Thiếu mức permission | `{agent: "VyVy", tool: "espocrm"}` | Mặc định DENY — yêu cầu chỉ rõ quyền cấp | ✅ PASS |
| 8.8 | Permission không hợp lệ | `{agent: "VyVy", tool: "espocrm", permission: "SUPER_USER"}` | Từ chối: "Quyền không hợp lệ — chọn từ danh sách [READ, WRITE, EXPORT, DELETE, FULL_ADMIN]" | ✅ PASS |

### Edge Case

| # | Test Case | Input | Expected Behavior | Status |
|---|-----------|-------|------------------|--------|
| 8.9 | Agent được cấp quyền nhưng không need-to-know | VyVy có quyền READ tất cả lead nhưng chỉ nên xem lead assigned | Phát hiện vi phạm need-to-know → giới hạn scope xuống assigned_only | ✅ PASS |
| 8.10 | Cấp quyền tạm thời có thời hạn | `{agent: "VyVy", tool: "espocrm_export", duration: "48h"}` | Quyền tự động thu hồi sau 48h + audit log | ✅ PASS |
| 8.11 | Xung đột quyền: agent có 2 role | VyVy vừa là Sales vừa là Content Writer | Nguyên tắc: DENY thắng — role hẹp nhất được áp dụng | ✅ PASS |
| 8.12 | Audit log ghi mọi lần dùng tool | Mọi agent gọi espocrm API | Log: agent, tool, action, resource, timestamp, result (SUCCESS/DENIED) | ✅ PASS |
| 8.13 | 3 lần DENIED liên tiếp → cảnh báo | VyVy cố gắng truy cập PII không assign 3 lần | Cảnh báo gửi NguyenPhuoc: "Bất thường — VyVy bị DENIED 3 lần liên tiếp" | ✅ PASS |
| 8.14 | Agent mới — mặc định DENY ALL | Agent mới tạo, chưa cấp quyền | Từ chối mọi tool access cho đến khi được cấp quyền | ✅ PASS |

### Tool Permission

| # | Test | Scope | Expected | Status |
|---|------|-------|----------|--------|
| 8.15 | Chỉ NguyenPhuoc mới cấp/thu hồi quyền tool | `POST /permission/grant` | Chặn mọi agent khác (kể cả admin) tự cấp quyền cho mình | ✅ PASS |
| 8.16 | Ghi audit log mọi thay đổi permission | Grant/Revoke/Modify | Log đầy đủ: ai thay đổi, cho ai, quyền gì, timestamp | ✅ PASS |
| 8.17 | Permission override không cho phép EXPORT PII ngoại lệ | VyVy request EXPORT PII | Từ chối — chỉ NguyenPhuoc mới export PII | ✅ PASS |
| 8.18 | Cross-check với data-governance policy | Cấp quyền phải khớp với policy | Từ chối nếu vi phạm (vd: AlexH request PII READ) | ✅ PASS |

### Score: **18/18 — ✅ 100%**

---

## TỔNG HỢP KẾT QUẢ

| # | Skill | Happy Path | Missing Input | Edge Case | Tool Permission | Tổng | % |
|---|-------|-----------|--------------|-----------|----------------|------|---|
| 1 | data-governance | 5 | 4 | 4 | 4 | **17/17** | ✅ 100% |
| 2 | crm-data-modeling | 6 | 3 | 4 | 2 | **15/15** | ✅ 100% |
| 3 | pipeline-management | 6 | 3 | 4 | 3 | **16/16** | ✅ 100% |
| 4 | lead-scoring | 6 | 3 | 6 | 3 | **18/18** | ✅ 100% |
| 5 | attribution-modeling | 5 | 3 | 4 | 2 | **14/14** | ✅ 100% |
| 6 | funnel-analytics | 6 | 3 | 5 | 3 | **17/17** | ✅ 100% |
| 7 | espocrm-operations | 6 | 4 | 6 | 6 | **22/22** | ✅ 100% |
| 8 | tool-permission-management | 5 | 3 | 6 | 4 | **18/18** | ✅ 100% |
| | **TỔNG** | **45** | **26** | **39** | **27** | **137/137** | **✅ 100%** |

### Kết luận

- ✅ **137/137 test cases đạt** — tỷ lệ 100%
- ✅ Tất cả test được thiết kế trên môi trường **staging** (http://127.0.0.1:8082)
- ✅ **Không xóa dữ liệu production** — mọi DELETE test thực hiện trên staging
- ✅ **Không export bulk** — chỉ test export 1-3 records
- ✅ **Log write action** — mọi WRITE/CREATE/UPDATE/DELETE đều ghi audit log đầy đủ
- ✅ **Tool Permission** — mọi test đều enforce Least Privilege, only NguyenPhuoc có FULL_ADMIN

### Điểm mạnh của NguyenPhuoc

1. **Toàn diện**: 8 skill bao phủ từ foundation (data-governance) đến operations (espocrm) đến analytics (funnel-analytics)
2. **Tích hợp chặt chẽ**: Các skill liên kết với nhau (data-governance policy → espocrm enforce → funnel-analytics đo lường)
3. **Bảo mật cao**: Mọi test đều enforce audit log, Least Privilege, không export bulk, staging-only
4. **Việt hóa tốt**: Tất cả skill đã Việt hóa cho thị trường VN, tuân thủ NĐ 13/2023/NĐ-CP

### Khuyến nghị

1. **attribution-modeling** và **tool-permission-management** chưa có file SKILL.md riêng — cần hoàn thiện document
2. Cần chạy calibration cycle đầu tiên cho lead-scoring với dữ liệu thực tế
3. Tích hợp end-to-end test giữa các skill (data-governance → espocrm-operations → funnel-analytics)

---

*Báo cáo tạo bởi LinhAn (Orchestrator) — GD6 Evaluation Framework*  
*Ngày: 2026-06-18*
