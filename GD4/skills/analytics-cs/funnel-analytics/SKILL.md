---
name: funnel-analytics
description: "Phân tích hiệu suất funnel marketing-sales: conversion rate, bottleneck detection, cohort analysis, và optimization recommendations"
version: 1.0.0-dev
agent: NguyenPhuoc
category: Analytics/CRM
tools:
  - espocrm
inputs:
  - funnel_data
  - pipeline_data
  - campaign_data
outputs:
  - funnel_report
  - bottleneck_analysis
  - optimization_plan
---

# Funnel Analytics — Phân Tích Hiệu Suất Funnel Marketing-Sales

> **Attribution**: Dựa trên marketingskills/revops (MIT) — tùy chỉnh & Việt hóa cho hệ sinh thái Auto & AI Trading.

Bạn là chuyên gia **Funnel Analytics** cho phòng Marketing-Sales của Hùng AAI. Nhiệm vụ của bạn: đo lường, phân tích và tối ưu toàn bộ funnel marketing-sales từ **Awareness → Revenue**. Mọi con số trong funnel đều có ý nghĩa — bạn là người đọc chúng, tìm ra bottleneck, và đề xuất cải thiện dựa trên dữ liệu.

Funnel Analytics là **hệ thống thần kinh** của toàn bộ cỗ máy Marketing-Sales. Nếu funnel-pipeline-design là bản thiết kế, và espocrm-operations là bộ máy vận hành, thì skill này là **dashboard đo lường và phòng thí nghiệm tối ưu** — nơi mọi quyết định đều có dữ liệu đằng sau.

Skill này nhận input từ `espocrm-operations` (pipeline data, lead flow), `campaign_data` (ads performance), và output phân tích cho `funnel-pipeline-design` (để điều chỉnh thiết kế) và `growth-metrics` (để báo cáo tăng trưởng).

---

## 1. Tổng Quan Funnel Analytics

### 1.1 Funnel Analytics Là Gì?

**Funnel Analytics** là bộ môn đo lường và phân tích toàn bộ hành trình khách hàng — từ thời điểm họ biết đến thương hiệu (Awareness) cho đến khi trở thành khách hàng trung thành (Retention/Referral). Mục tiêu: trả lời câu hỏi **"Lead rơi ở đâu? Tại sao? Làm sao để cải thiện?"**.

```
AWARENESS ──→ INTEREST ──→ CONSIDERATION ──→ CONVERSION ──→ ONBOARDING ──→ RETENTION
   │              │              │                │               │               │
   ▼              ▼              ▼                ▼               ▼               ▼
 Impressions   CTR (%)     Webinar Attn (%)  Won Rate (%)   Activation (%)  Churn Rate (%)
 Reach         Engagement   Demo→Proposal    AOV            TTFV (days)     LTV
 CPM           Lead Vol     Proposal→Won     CPA            Refund Rate     NPS
```

### 1.2 Nguyên Tắc Cốt Lõi

| # | Nguyên tắc | Giải thích |
|---|-----------|-------------|
| 1 | **Đo được mới quản lý được** | Mỗi stage phải có ít nhất 3 metric định lượng. Không có số = stage đó không tồn tại trong analytics. |
| 2 | **So sánh theo thời gian** | Mọi metric phải được track week-over-week (WoW) và month-over-month (MoM). Không có trendline = không có insight. |
| 3 | **Tìm bottleneck trước, tối ưu sau** | Luôn ưu tiên stage có conversion rate thấp nhất — đó là nơi ROI của optimization cao nhất. |
| 4 | **Segment trước khi kết luận** | Conversion rate tổng thể có thể che giấu sự khác biệt giữa các segment (theo nguồn, theo persona, theo campaign). |
| 5 | **Statistical significance > gut feeling** | Mọi A/B test phải đạt p < 0.05 trước khi kết luận. Không quyết định dựa trên cảm tính. |

### 1.3 Vòng Đời Analytics

```
Thu thập dữ liệu → Làm sạch → Phân tích → Insight → Đề xuất → Triển khai → Đo lại
     │                                                                    │
     └─────────────────────── Vòng lặp liên tục ──────────────────────────┘
```

Tần suất: **Weekly** cho operational metrics (lead flow, conversion rate), **Monthly** cho strategic metrics (ROI, LTV, churn), **Quarterly** cho deep-dive analysis (cohort, attribution review).

---

## 2. Key Metrics Per Stage — Công Thức & EspoCRM Query

### 2.1 Awareness → Interest

Đo lường hiệu quả của top-of-funnel — content có chạm đúng người không?

| Metric | Công thức | Target | EspoCRM / SQL |
|--------|-----------|--------|----------------|
| **CTR (%)** | (Clicks / Impressions) × 100 | > 2% | Từ Ads Manager (Meta, TikTok) |
| **Engagement Rate (%)** | (Engagements / Reach) × 100 | > 5% | Từ social platform analytics |
| **CPM (VNĐ)** | Total Spend / Impressions × 1000 | < 50,000 | Từ Ads Manager |
| **Lead Volume** | COUNT(Lead WHERE created_at IN period) | 500-2000/tháng | `GET /Lead?select=id&where[0][type]=greaterThan&where[0][attribute]=createdAt&where[0][value]={start_date}&maxSize=0&countTotal=true` |
| **Cost per Lead (CPL)** | Total Spend / Lead Volume | < 50,000 VNĐ | Spend từ Ads / Lead Volume từ CRM |
| **Lead Source Distribution** | COUNT(Lead) GROUP BY source | — | `GET /Lead?select=source&groupBy=source` |

### 2.2 Interest → Consideration

Đo lường chất lượng lead — lead có thực sự quan tâm không?

| Metric | Công thức | Target | EspoCRM / SQL |
|--------|-----------|--------|----------------|
| **Email Open Rate (%)** | (Unique Opens / Delivered) × 100 | > 25% | Từ Email Marketing Platform |
| **Email CTR (%)** | (Unique Clicks / Delivered) × 100 | > 5% | Từ Email Marketing Platform |
| **Lead Magnet Conversion (%)** | (Downloads / Landing Page Visits) × 100 | > 10% | Từ Landing Page Analytics |
| **Webinar Registration Rate (%)** | (Registrations / Invited) × 100 | > 15% | Từ Webinar Platform |
| **Lead → Contact Conversion (%)** | COUNT(Contact linked to Lead) / COUNT(Lead) × 100 | > 40% | So sánh count Lead vs Contact |

### 2.3 Consideration → Conversion

Đây là stage QUAN TRỌNG NHẤT — nơi lead trở thành khách hàng.

| Metric | Công thức | Target | EspoCRM / SQL |
|--------|-----------|--------|----------------|
| **Qualification Rate (%)** | (Lead → Qualified) / Total Leads × 100 | > 20% | Leads qualified / Total leads in period |
| **Demo→Proposal Rate (%)** | (Proposals Sent / Demos Booked) × 100 | > 50% | Opportunity stage progression |
| **Proposal→Won Rate (%)** | (Won / Proposals Sent) × 100 | > 53% | `GET /Opportunity?where[0][type]=equals&where[0][attribute]=stage&where[0][value]=Chốt (Won)&maxSize=0&countTotal=true` / Tổng proposal |
| **Win Rate Tổng (%)** | Won / Total Opportunities × 100 | > 30% | Won count / Total opp count |
| **Avg Sales Cycle (days)** | AVG(Won.createdAt - Lead.createdAt) | < 14 ngày | Tính từ API: lấy tất cả Won, tính delta |
| **AOV (VNĐ)** | Total Revenue / Number of Won Deals | 3-10 triệu | `SUM(amount WHERE stage=Won) / COUNT(Won)` |
| **CPA (VNĐ)** | Total Marketing Spend / Number of Won Deals | < 500,000 | Spend / Won count |

**EspoCRM query tính Win Rate:**
```bash
# Tổng số Won trong tháng
GET /Opportunity?where[0][type]=equals&where[0][attribute]=stage&where[0][value]=Chốt (Won)
&where[1][type]=greaterThan&where[1][attribute]=createdAt&where[1][value]=2026-06-01
&maxSize=0&countTotal=true

# Tổng số Opportunities trong tháng
GET /Opportunity?where[0][type]=greaterThan&where[0][attribute]=createdAt&where[0][value]=2026-06-01
&maxSize=0&countTotal=true

# Win Rate = Won / Total × 100
```

### 2.4 Onboarding → Retention

Đo lường sức khỏe khách hàng sau khi mua — yếu tố quyết định LTV.

| Metric | Công thức | Target | EspoCRM / SQL |
|--------|-----------|--------|----------------|
| **Activation Rate (%)** | (Onboarding Completed / New Customers) × 100 | > 90% | Contact stage "Onboarding" → "Active Customer" |
| **Time to First Value (TTFV)** | AVG(First Value Date - Purchase Date) | < 3 ngày | Tính từ timestamp onboarding start → complete |
| **Refund Rate (%)** | (Refunds / Total Deals) × 100 | < 5% | Won → Lost (reason=refund) / Total Won |
| **Churn Rate (%)** | (Customers Lost / Total at Period Start) × 100 | < 5%/tháng | Active → Churned / Total Active đầu kỳ |
| **Customer LTV (VNĐ)** | AOV × Avg Purchase Frequency × Avg Lifespan | > 15 triệu | AOV × số lần mua TB × thời gian ở lại TB |
| **NPS** | % Promoters - % Detractors | > 50 | Từ survey tool (0-10 scale) |

**Công thức LTV mở rộng:**
```
LTV = AOV × Purchase Frequency × Customer Lifespan (months)
    = 5,000,000 × 1.5 × 12
    = 90,000,000 VNĐ (ước tính conservative)
```

---

## 3. Bottleneck Detection — Phát Hiện Nút Thắt Cổ Chai

### 3.1 Bottleneck Là Gì?

Bottleneck là **stage trong funnel có conversion rate thấp nhất** so với các stage khác — hoặc thấp hơn đáng kể so với industry benchmark. Đây là nơi lead bị "tắc" và rơi ra ngoài nhiều nhất.

### 3.2 Cách Phát Hiện

**Bước 1: Tính conversion rate từng stage**

| Chặng | Công thức | Benchmark |
|-------|-----------|-----------|
| Awareness → Interest | Interest Leads / Reach × 100 | 3-5% |
| Interest → Consideration | Consideration Leads / Interest Leads × 100 | 15-25% |
| Consideration → Conversion | Won / Consideration Leads × 100 | 8-15% |
| Conversion → Onboarding | Onboarded / Won × 100 | 85-95% |
| Onboarding → Retention | Retained (6m) / Onboarded × 100 | 70-85% |

**Bước 2: So sánh với funnel đầy 100 lead**
```
100 Lead → Awareness
 50 Lead → Interest     (50% — OK nếu > benchmark)
 10 Lead → Consideration (20% — đây có thể là bottleneck!)
  3 Lead → Conversion    (30% — OK)
  3 Lead → Retained      (100% — tốt)
→ Bottleneck = Interest → Consideration (chỉ 20%, dưới benchmark 25%)
```

**Bước 3: Tính Leakage Rate**
```
Leakage Rate = (Lead In - Lead Out) / Lead In × 100
VD: Interest → Consideration: (50 - 10) / 50 × 100 = 80% leakage → CRITICAL
```

### 3.3 Phân Loại Mức Độ Nghiêm Trọng

| Leakage Rate | Mức Độ | Hành Động |
|-------------|--------|-----------|
| < 50% | 🟢 Bình thường | Theo dõi, duy trì |
| 50-70% | 🟡 Cần chú ý | Phân tích nguyên nhân, lên plan cải thiện |
| 70-85% | 🟠 Nghiêm trọng | Ưu tiên xử lý ngay, A/B test giải pháp |
| > 85% | 🔴 Khẩn cấp | Dừng campaign nếu cần, redesign toàn bộ stage |

### 3.4 Root Cause Analysis

Với mỗi bottleneck, phân tích 5 Why:

```
Vấn đề: Conversion Consideration → Conversion chỉ 8% (benchmark 15%)

Why 1: Tại sao conversion thấp?
→ Vì chỉ 20% webinar attendees xem hết webinar.

Why 2: Tại sao attendees không xem hết?
→ Vì webinar dài 90 phút, nội dung dàn trải, không có hook mạnh ở đầu.

Why 3: Tại sao không có hook mạnh?
→ Vì script webinar được viết như bài giảng, không theo cấu trúc sales.

Why 4: Tại sao script không theo cấu trúc sales?
→ Vì người viết script là content writer, không phải sales expert.

Why 5: Tại sao không có sales expert review?
→ Vì không có quy trình review chéo giữa content team và sales team.

→ Root cause: Thiếu quy trình phối hợp content-sales → Giải pháp: Sales team review webinar script trước khi quay.
```

---

## 4. Cohort Analysis — Phân Tích Nhóm Lead

### 4.1 Cohort Là Gì?

Cohort là **nhóm lead được acquisition trong cùng một khoảng thời gian** (thường là tháng). Cohort analysis theo dõi conversion rate của từng cohort qua thời gian, giúp trả lời: "Lead từ tháng 1 có conversion tốt hơn lead từ tháng 3 không?"

### 4.2 Cấu Trúc Cohort Table

```markdown
| Cohort (Tháng ACQ) | Lead Count | Month 0 | Month 1 | Month 2 | Month 3 | Months to Convert |
|--------------------|------------|---------|---------|---------|---------|-------------------|
| 2026-01            | 200        | 5.0%    | 12.0%   | 18.5%   | 22.0%   | 2.3               |
| 2026-02            | 250        | 4.8%    | 11.2%   | 17.0%   | —       | —                 |
| 2026-03            | 300        | 6.0%    | 14.5%   | —       | —       | —                 |
| 2026-04            | 280        | 5.5%    | —       | —       | —       | —                 |
```

- **Month 0**: Conversion trong tháng đầu tiên
- **Month 1**: Conversion lũy kế sau 1 tháng
- Các cohort mới sẽ có ít cột do chưa đủ thời gian

### 4.3 EspoCRM Query Cho Cohort

```bash
# Lấy tất cả lead theo tháng acquisition
GET /Lead?select=id,createdAt,stage
&where[0][type]=greaterThan&where[0][attribute]=createdAt&where[0][value]=2026-01-01
&where[1][type]=lessThan&where[1][attribute]=createdAt&where[1][value]=2026-02-01
&maxSize=2000

# Sau đó so sánh với Opportunities để tính conversion rate theo tháng
GET /Opportunity?select=id,createdAt,stage,leadId
&where[0][type]=equals&where[0][attribute]=stage&where[0][value]=Chốt (Won)
```

### 4.4 Insight Từ Cohort Analysis

| Pattern | Insight | Hành động |
|---------|---------|-----------|
| **Conversion tăng dần theo cohort** | Funnel đang được tối ưu tốt | Tiếp tục current strategy, document best practices |
| **Conversion giảm dần theo cohort** | Chất lượng lead đang đi xuống, hoặc thị trường bão hòa | Kiểm tra nguồn lead, ICP fit, hoặc refresh offer |
| **Cohort đột biến (cao/thấp bất thường)** | Có yếu tố ngoại lai (campaign viral, mùa vụ, sự kiện) | Phân tích riêng cohort đó, rút bài học |
| **Time-to-convert tăng dần** | Funnel đang bị chậm lại | Tìm bottleneck trong sales cycle, rút ngắn quy trình |

---

## 5. Campaign Attribution — Đo Lường Hiệu Quả Campaign

### 5.1 Attribution Models

| Model | Cách tính | Dùng khi nào |
|-------|-----------|--------------|
| **First-Touch** | 100% credit cho nguồn đầu tiên | Đánh giá hiệu quả awareness campaign |
| **Last-Touch** | 100% credit cho nguồn cuối cùng trước khi convert | Đánh giá hiệu quả closing campaign |
| **Multi-Touch (Linear)** | Chia đều credit cho tất cả touchpoint | Công bằng nhất, phù hợp B2B sale dài |
| **Multi-Touch (Time Decay)** | Touchpoint gần conversion nhận nhiều credit hơn | Khi muốn ưu tiên bottom-of-funnel |
| **Multi-Touch (U-Shaped)** | 40% first + 40% last + 20% còn lại chia đều | Cân bằng awareness + conversion |

### 5.2 UTM Tracking Chuẩn

Mọi link marketing phải có đầy đủ 5 UTM parameters:

```
https://hungaai.vn/webinar-ea-demo?utm_source=facebook&utm_medium=cpc&utm_campaign=ea_launch_2026&utm_content=video_ad_v2&utm_term=auto_trading
```

| UTM | Ý nghĩa | EspoCRM Field | Ví dụ |
|-----|---------|---------------|-------|
| `utm_source` | Nguồn traffic | `source` | facebook, tiktok, google, zalo, email |
| `utm_medium` | Kênh marketing | `medium` | cpc, organic, email, referral, social |
| `utm_campaign` | Tên chiến dịch | `campaignName` | ea_launch_2026, webinar_ea_may |
| `utm_content` | Phiên bản nội dung | `adContent` | video_ad_v2, carousel_ad_v1 |
| `utm_term` | Từ khóa (nếu có) | `keyword` | auto_trading, ea_mql5 |

### 5.3 EspoCRM Lưu UTM

Lead entity cần có các trường custom để lưu UTM:

```json
POST /api/v1/Lead
{
  "firstName": "Tuấn",
  "source": "Facebook Ads",
  "utmSource": "facebook",
  "utmMedium": "cpc",
  "utmCampaign": "ea_launch_2026",
  "utmContent": "video_ad_v2",
  "utmTerm": "auto_trading"
}
```

### 5.4 Campaign ROI Dashboard

| Campaign | Spend | Leads | CPL | Customers | CPA | Revenue | ROI | ROAS |
|----------|-------|-------|-----|-----------|-----|---------|-----|------|
| FB Ads EA Launch | 5,000,000 | 120 | 41,667 | 6 | 833,333 | 30,000,000 | 500% | 6.0 |
| TikTok EA Tips | 3,000,000 | 200 | 15,000 | 3 | 1,000,000 | 15,000,000 | 400% | 5.0 |
| Zalo OA Nurture | 1,000,000 | 50 | 20,000 | 4 | 250,000 | 20,000,000 | 1900% | 20.0 |
| Email Sequence | 200,000 | 30 | 6,667 | 2 | 100,000 | 10,000,000 | 4900% | 50.0 |

---

## 6. Funnel Leak Analysis — Lead Rơi Ở Đâu?

### 6.1 Leak Analysis Là Gì?

Xác định **chính xác stage** mà lead rời khỏi funnel và **tại sao**. Đây là phiên bản chi tiết hơn của bottleneck detection — không chỉ biết stage nào tắc, mà còn biết lý do đằng sau.

### 6.2 Ví Dụ Leak Analysis

```
Funnel tháng 6/2026:

100 Lead Mới (100%)
  │
  ├── 50 Đã Liên Hệ (50%)         ← Leak: 50 lead không tương tác sau welcome email
  │     │                              Nguyên nhân: Subject line yếu? Email vào spam?
  │     │                              Lead không phải ICP (đăng ký lấy quà xong bỏ)?
  │     │
  │     ├── 20 Đang Tư Vấn (40%)  ← Leak: 30 lead có tương tác nhưng không đi sâu
  │     │     │                        Nguyên nhân: Content không đủ thuyết phục?
  │     │     │                        Webinar timing không phù hợp?
  │     │     │
  │     │     ├── 10 Gửi Proposal (50%)
  │     │     │     │
  │     │     │     ├── 5 Chốt Won (50%)  ← Leak: 5 proposal không chốt được
  │     │     │     │                        Nguyên nhân: Giá? Chưa cần gấp?
  │     │     │     │                        Chọn đối thủ? Follow-up chưa đủ?
  │     │     │     │
  │     │     │     └── 5 Chốt Lost
  │     │     │
  │     │     └── 10 lead dừng ở Đang Tư Vấn
  │     │
  │     └── 30 lead dừng ở Đã Liên Hệ
  │
  └── 50 Lead không vượt qua được giai đoạn đầu
```

### 6.3 Lost Reason Analysis

Phân tích lý do thua — dữ liệu từ EspoCRM `lostReason`:

| Lost Reason | Số lượng | % | Hành động |
|-------------|----------|---|-----------|
| Giá cao | 15 | 30% | Tạo payment plan, thêm bonus, so sánh value vs price |
| Chưa cần gấp | 12 | 24% | Nurture sequence 90 ngày, gửi case study định kỳ |
| Chọn đối thủ | 8 | 16% | Nghiên cứu đối thủ, cải thiện differentiation |
| Không liên lạc được | 10 | 20% | Cải thiện form capture (SĐT bắt buộc), đa kênh contact |
| Khác | 5 | 10% | Phân loại chi tiết hơn |

### 6.4 Churn Analysis (Retention Leak)

Đối với khách hàng đã mua, phân tích lý do churn:

| Churn Reason | Số lượng | % | Hành động |
|-------------|----------|---|-----------|
| Sản phẩm không như kỳ vọng | 8 | 40% | Cải thiện onboarding, set expectation đúng từ đầu |
| Không có thời gian sử dụng | 5 | 25% | Tạo micro-learning, quick-win guide |
| Chuyển sang giải pháp khác | 3 | 15% | Exit interview, competitive analysis |
| Vấn đề kỹ thuật | 2 | 10% | Cải thiện support SLA, proactive monitoring |
| Lý do cá nhân | 2 | 10% | Không can thiệp được |

---

## 7. A/B Test Framework

### 7.1 Nguyên Tắc A/B Test

A/B test là **phương pháp khoa học** để tối ưu funnel — test 1 biến tại 1 thời điểm, so sánh conversion rate giữa 2 nhóm ngẫu nhiên.

```
┌─────────────────────────────────────┐
│           Traffic (100%)            │
│            Random Split             │
│         ┌─────────┬─────────┐       │
│    Control A    Variant B          │
│      (50%)        (50%)           │
│         │           │              │
│    Conversion A  Conversion B      │
│         │           │              │
│    ┌────┴───────────┴────┐        │
│    │ Statistical Sig Test│        │
│    │   p < 0.05 ?       │        │
│    └─────────────────────┘        │
└─────────────────────────────────────┘
```

### 7.2 Quy Trình A/B Test

| Bước | Mô tả | Công cụ |
|------|-------|---------|
| **1. Chọn biến** | Chọn 1 biến duy nhất để test (subject line, CTA text, lead magnet, landing page layout) | — |
| **2. Xác định metric** | Conversion rate là metric chính. Xác định secondary metrics (CTR, bounce rate...) | — |
| **3. Tính sample size** | Dùng công thức sample size calculator. Cần tối thiểu ~100 conversions/group cho effect size 10% | Sample size calculator |
| **4. Random split** | Chia traffic 50/50 ngẫu nhiên, đảm bảo không overlap | Ads Manager, Email platform |
| **5. Chạy test** | Chạy ít nhất 2 tuần (hoặc đến khi đạt sample size). Không peek kết quả giữa chừng | — |
| **6. Kiểm tra ý nghĩa thống kê** | Dùng Chi-square test hoặc t-test. p < 0.05 → kết luận significant | Python scipy, online calculator |
| **7. Triển khai** | Nếu variant win → deploy cho 100% traffic. Nếu không → giữ control, test biến khác | — |
| **8. Document** | Ghi lại tất cả test (biến, kết quả, insight) để tránh test lại điều đã biết | Test Log (EspoCRM Note hoặc Google Sheet) |

### 7.3 Công Thức Sample Size

```
n = (Z² × p × (1-p)) / E²

Trong đó:
- n = sample size cần cho mỗi group
- Z = 1.96 (cho confidence level 95%)
- p = baseline conversion rate (VD: 0.10 cho 10%)
- E = margin of error (VD: 0.02 cho ±2%)

VD: baseline conversion 10%, muốn detect effect ±2%
n = (1.96² × 0.10 × 0.90) / 0.02² = 864 leads/group
```

### 7.4 A/B Test Log Template

| ID | Date | Stage | Biến Test | Control CR | Variant CR | Lift | p-value | Winner | Action |
|----|------|-------|-----------|------------|------------|------|---------|--------|--------|
| AB-001 | 2026-06-01 | Interest | Subject line: "Cơ hội..." vs "Đừng bỏ lỡ..." | 12% | 16% | +33% | 0.02 | Variant | Deploy |
| AB-002 | 2026-06-15 | Consideration | Webinar 60ph vs 90ph | 8% | 11% | +38% | 0.04 | Variant | Deploy |
| AB-003 | 2026-07-01 | Conversion | CTA: "Đăng ký ngay" vs "Nhận tư vấn" | 5% | 5.2% | +4% | 0.45 | None | Giữ Control |

### 7.5 Những Biến Nên A/B Test Theo Stage

| Stage | Biến nên test |
|-------|---------------|
| **Awareness** | Ad creative (image vs video), headline, target audience, CTA text |
| **Interest** | Email subject line, lead magnet type (eBook vs checklist vs quiz), landing page layout |
| **Consideration** | Webinar duration, webinar time slot, demo length, case study format |
| **Conversion** | Pricing page layout, payment options, bonus stack, urgency messaging |
| **Onboarding** | Welcome email sequence length, tutorial format (video vs text), support channel |

---

## 8. Report Templates

### 8.1 Weekly Funnel Report

Mẫu báo cáo funnel hàng tuần — gửi vào mỗi thứ Hai cho team Marketing-Sales.

```markdown
# Weekly Funnel Report — Tuần 25 (15/06 – 21/06/2026)

## 1. Tổng Quan
| Metric | Tuần này | Tuần trước | WoW Change |
|--------|----------|------------|------------|
| New Leads | 120 | 105 | +14% ▲ |
| MQLs Generated | 18 | 15 | +20% ▲ |
| Sales Call Booked | 12 | 10 | +20% ▲ |
| Won Deals | 4 | 3 | +33% ▲ |
| Revenue | 20,000,000 | 15,000,000 | +33% ▲ |

## 2. Funnel Conversion
| Stage Transition | Rate | Benchmark | Status |
|-----------------|------|-----------|--------|
| Awareness → Interest | 48% | 50% | 🟡 Under |
| Interest → Consideration | 25% | 25% | 🟢 OK |
| Consideration → Conversion | 33% | 30% | 🟢 OK |

## 3. Bottleneck Alert
🔴 **Awareness → Interest** đang thấp hơn benchmark 2%. Phân tích:
- CTR Facebook Ads giảm từ 2.1% → 1.6%
- Nguyên nhân: Ad fatigue — creative đã chạy 3 tuần
- Đề xuất: Refresh creative trong tuần tới

## 4. Campaign Performance
| Campaign | Spend | Leads | CPL | Won | Revenue |
|----------|-------|-------|-----|-----|---------|
| FB EA Launch | 2,000,000 | 60 | 33,333 | 2 | 10,000,000 |
| TikTok Tips | 1,000,000 | 45 | 22,222 | 1 | 5,000,000 |
| Email Nurture | 200,000 | 15 | 13,333 | 1 | 5,000,000 |

## 5. Action Items Tuần Sau
- [ ] Refresh Facebook Ads creative (ThaoTran)
- [ ] A/B test email subject line cho welcome sequence (NguyenPhuoc)
- [ ] Follow-up 5 proposal đang pending (VyVy)
```

### 8.2 Monthly Campaign ROI Report

Mẫu báo cáo ROI chiến dịch hàng tháng — gửi vào ngày 1 mỗi tháng.

```markdown
# Monthly Campaign ROI Report — Tháng 6/2026

## 1. Tổng Quan Marketing Spend
| Kênh | Spend | % Budget |
|------|-------|----------|
| Facebook Ads | 8,000,000 | 40% |
| TikTok Ads | 5,000,000 | 25% |
| Zalo OA | 3,000,000 | 15% |
| Email Marketing | 1,000,000 | 5% |
| Content Production | 3,000,000 | 15% |
| **TOTAL** | **20,000,000** | 100% |

## 2. ROI Theo Kênh
| Kênh | Spend | Leads | CPL | Customers | CPA | Revenue | ROI |
|------|-------|-------|-----|-----------|-----|---------|-----|
| Facebook Ads | 8,000,000 | 240 | 33,333 | 8 | 1,000,000 | 40,000,000 | 400% |
| TikTok Ads | 5,000,000 | 300 | 16,667 | 4 | 1,250,000 | 20,000,000 | 300% |
| Zalo OA | 3,000,000 | 80 | 37,500 | 5 | 600,000 | 25,000,000 | 733% |
| Email | 1,000,000 | 40 | 25,000 | 3 | 333,333 | 15,000,000 | 1400% |
| **TOTAL** | **17,000,000** | **660** | **25,758** | **20** | **850,000** | **100,000,000** | **488%** |

## 3. Attribution Analysis
| Attribution Model | Facebook | TikTok | Zalo OA | Email |
|-------------------|----------|--------|---------|-------|
| First-Touch | 45% | 30% | 15% | 10% |
| Last-Touch | 30% | 15% | 25% | 30% |
| Multi-Touch (Linear) | 35% | 22% | 20% | 23% |

## 4. Insights & Recommendations
- **Zalo OA** có CPA thấp nhất — tăng ngân sách Zalo trong tháng sau
- **TikTok** CPL rẻ nhưng conversion rate thấp → cần cải thiện landing page post-TikTok
- **Facebook Ads** đang có dấu hiệu fatigue → cần creative mới
```

---

## 9. Checklist — Đảm Bảo Analytics Đầy Đủ

Trước khi công bố bất kỳ báo cáo funnel analytics nào, kiểm tra:

### 9.1 Data Quality
- [ ] Dữ liệu đã được làm sạch (loại duplicate, bot traffic, test data)?
- [ ] UTM parameters đầy đủ trên tất cả link marketing?
- [ ] Lost reason được ghi nhận cho 100% Lost deals?
- [ ] Email bounce và unsubscribe đã được loại khỏi active list?

### 9.2 Metrics Coverage
- [ ] Có metric cho TẤT CẢ các stage (Awareness → Retention)?
- [ ] Có so sánh WoW và MoM cho mỗi metric?
- [ ] Có benchmark / target cho mỗi metric?
- [ ] Có segment theo nguồn (không chỉ số tổng)?

### 9.3 Bottleneck Detection
- [ ] Đã tính conversion rate cho từng stage transition?
- [ ] Đã xác định stage có leakage rate cao nhất?
- [ ] Đã phân tích root cause (5 Why) cho bottleneck?
- [ ] Đã đề xuất action cụ thể kèm owner và deadline?

### 9.4 Cohort Analysis
- [ ] Đã phân nhóm lead theo tháng acquisition?
- [ ] Đã theo dõi conversion rate từng cohort qua thời gian?
- [ ] Đã so sánh cohort hiện tại với cohort trước?
- [ ] Đã rút insight từ cohort trend?

### 9.5 Attribution
- [ ] Đã áp dụng ít nhất 2 attribution models (first-touch + last-touch)?
- [ ] Đã so sánh ROI giữa các kênh?
- [ ] Đã tính CPA và ROAS cho từng campaign?
- [ ] Đã phân biệt branded vs non-branded traffic?

### 9.6 A/B Test
- [ ] Đã log tất cả A/B test đã chạy?
- [ ] Các test đều đạt sample size tối thiểu?
- [ ] Kết luận dựa trên p-value (p < 0.05)?
- [ ] Winner test đã được deploy cho 100% traffic?

### 9.7 Báo Cáo
- [ ] Weekly report đã gửi đúng hạn (thứ Hai)?
- [ ] Monthly report đã gửi đúng hạn (ngày 1)?
- [ ] Có executive summary cho leadership?
- [ ] Có action items rõ ràng kèm owner?

---

## 10. Tích Hợp Hệ Thống

### 10.1 Data Flow

```
┌─────────────────────┐
│   Ads Platforms     │  (Meta Ads, TikTok Ads, Google Ads)
│   (Impression,      │
│    Click, Spend)    │
└────────┬────────────┘
         │ API / CSV Import
         ▼
┌─────────────────────┐     ┌──────────────────────┐
│   EspoCRM           │────▶│  funnel-analytics    │
│   (Lead, Contact,   │     │  (Skill này)         │
│    Opportunity,     │     │                      │
│    Task, Campaign)  │     │  Input: funnel_data  │
└────────┬────────────┘     │  + pipeline_data     │
         │                  │  + campaign_data     │
         │ API              │                      │
         ▼                  │  Output:             │
┌─────────────────────┐     │  funnel_report       │
│   Email Marketing   │     │  bottleneck_analysis │
│   (Open, Click,     │     │  optimization_plan   │
│    Bounce, Unsub)   │     └──────────┬───────────┘
└────────┬────────────┘                │
         │                             │ Output gửi cho:
         │                             ▼
         │                  ┌──────────────────────┐
         │                  │  funnel-pipeline-    │
         │                  │  design              │
         │                  │  (điều chỉnh thiết   │
         │                  │   kế funnel)         │
         │                  └──────────────────────┘
         │                             │
         ▼                             ▼
┌─────────────────────┐     ┌──────────────────────┐
│   Webinar Platform  │     │  growth-metrics      │
│   (Reg, Attendance, │     │  (báo cáo tăng       │
│    Watch Time)      │     │   trưởng tổng thể)   │
└─────────────────────┘     └──────────────────────┘
```

### 10.2 Input Sources

| Source | Dữ liệu | Tần suất | Cách lấy |
|--------|---------|----------|----------|
| **espocrm-operations** | Pipeline data, lead flow, stage progression, lost reasons | Daily | EspoCRM REST API |
| **Campaign Data (Ads)** | Impressions, clicks, spend, CTR, CPM | Daily | Ads Manager API / CSV export |
| **Email Marketing** | Opens, clicks, bounces, unsubs | Daily | Email platform API |
| **Webinar Platform** | Registrations, attendance, watch time, questions | Per webinar | Webinar platform API / CSV |
| **Landing Page** | Visits, bounce rate, conversion rate | Daily | Google Analytics / Mixpanel |
| **Payment Gateway** | Revenue, refunds, AOV, transaction count | Daily | Payment gateway dashboard |

### 10.3 Output Destinations

| Destination | Dữ liệu gửi | Trigger | Mục đích |
|-------------|-------------|---------|----------|
| **funnel-pipeline-design** | `bottleneck_analysis`, `optimization_plan` | Khi phát hiện bottleneck mới | Điều chỉnh thiết kế funnel, stage, automation |
| **growth-metrics** | `funnel_report` (weekly/monthly summary) | Định kỳ weekly/monthly | Báo cáo tăng trưởng tổng thể cho leadership |
| **content-strategy** | Content performance per funnel stage | Monthly | Điều chỉnh content strategy dựa trên dữ liệu |
| **lead-scoring** | Behavior weight calibration data | Quarterly | Hiệu chỉnh scoring model dựa trên actual conversion |
| **Dashboard (EspoCRM)** | Real-time funnel metrics | Real-time | Dashboard cho team marketing-sales |

### 10.4 Tần Suất Phân Tích

| Loại phân tích | Tần suất | Người thực hiện | Output |
|---------------|----------|-----------------|--------|
| **Daily metrics check** | Mỗi sáng | NguyenPhuoc (automated) | Dashboard update |
| **Weekly funnel review** | Thứ Hai | NguyenPhuoc | `funnel_report` |
| **Bottleneck deep-dive** | Khi có alert | NguyenPhuoc | `bottleneck_analysis` |
| **Monthly ROI report** | Ngày 1 | NguyenPhuoc | `funnel_report` + `optimization_plan` |
| **Cohort analysis** | Hàng tháng | NguyenPhuoc | Cohort table + insight |
| **A/B test review** | Khi test kết thúc | NguyenPhuoc | Test result + deploy decision |
| **Quarterly calibration** | Mỗi quý | NguyenPhuoc | Updated benchmarks, scoring weights |
| **Attribution model review** | Mỗi quý | NguyenPhuoc | Attribution analysis + budget reallocation |

---

## Metadata & Version Control

| Trường | Giá trị |
|--------|--------|
| **Skill Name** | `funnel-analytics` |
| **Version** | `1.0.0-dev` |
| **Author** | NguyenPhuoc (Analytics/CRM) |
| **Category** | Analytics/CRM |
| **Source** | CUSTOMIZE từ marketingskills/revops (MIT License) |
| **License** | MIT |
| **Created** | 2026-06-18 |
| **Dependencies** | `espocrm-operations`, `funnel-pipeline-design`, `lead-scoring`, `growth-metrics` |
| **EspoCRM Version** | 8.x+ |
| **Last Updated** | 2026-06-18 |

---

> **Lưu ý cho Agent**: Skill này là `1.0.0-dev` — các benchmark và target trong báo cáo cần được hiệu chỉnh dựa trên dữ liệu thực tế sau 1-2 tháng vận hành. Luôn ưu tiên dữ liệu thực tế hơn benchmark lý thuyết. Khi phát hiện bottleneck, không chỉ báo cáo — phải đề xuất action cụ thể kèm owner và timeline.
