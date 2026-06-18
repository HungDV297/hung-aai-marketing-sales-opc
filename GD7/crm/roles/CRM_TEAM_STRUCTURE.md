# Cấu Trúc Đội Ngũ CRM

## 1. Marketing Team

### Sơ Đồ Tổ Chức

```
┌─────────────────────────────────────┐
│       Marketing Manager (MK_MGR)    │
│         Quản lý Marketing           │
└────────────────┬────────────────────┘
                 │
        ┌────────┴────────┐
        │                 │
┌───────┴──────┐  ┌──────┴──────┐
│ Marketing    │  │ Marketing   │
│ Agent 1      │  │ Agent 2     │
│ (MK_AGT)     │  │ (MK_AGT)    │
└──────────────┘  └─────────────┘
```

### Vai Trò & Trách Nhiệm

| Vai trò | Số lượng | Trách nhiệm chính |
|---------|----------|-------------------|
| Marketing Manager | 1 | Chiến lược marketing, quản lý ngân sách, phân tích KPI, phê duyệt chiến dịch |
| Marketing Agent | 2-3 | Xử lý lead inbound, nurturing, scoring, tạo chiến dịch, quản lý content |

### Nhiệm Vụ Chi Tiết

**Marketing Manager:**
- Xây dựng chiến lược marketing theo quý
- Quản lý ngân sách chiến dịch
- Phân tích ROI chiến dịch
- Duyệt chiến dịch mới
- Báo cáo KPI cho Ban lãnh đạo
- Phối hợp với Sales Manager về handoff quality

**Marketing Agent:**
- Thu thập và xử lý lead từ các kênh
- Chạy chiến dịch nurture email
- Chấm điểm lead (scoring)
- Chuyển MQL cho Sales Agent
- Tạo và quản lý content magnet
- Theo dõi campaign performance
- Phát hiện và loại bỏ spam leads

### KPI Marketing

| KPI | Target | Tần suất đo |
|-----|--------|-------------|
| New Leads / tháng | 500+ | Tháng |
| MQL / tháng | 100+ (≥ 20% New) | Tháng |
| Cost per Lead | Theo ngân sách | Tháng |
| Campaign ROI | ≥ 3x | Quý |
| Lead Response Time | ≤ 1h | Tuần |

---

## 2. Sales Team

### Sơ Đồ Tổ Chức

```
┌──────────────────────────────────────┐
│        Sales Manager (SL_MGR)        │
│         Quản lý Bán Hàng             │
└────────────────┬─────────────────────┘
                 │
        ┌────────┴────────┐
        │                 │
┌───────┴──────┐  ┌──────┴──────┐
│ Sales Agent 1│  │ Sales Agent │
│ (SL_AGT)     │  │ 2 (SL_AGT)  │
└──────────────┘  └─────────────┘
```

### Vai Trò & Trách Nhiệm

| Vai trò | Số lượng | Trách nhiệm chính |
|---------|----------|-------------------|
| Sales Manager | 1 | Quản lý pipeline, coaching, duyệt chiết khấu, forecast |
| Sales Agent | 2-4 | Xử lý cơ hội, demo, negotiation, chốt deal |

### Nhiệm Vụ Chi Tiết

**Sales Manager:**
- Quản lý sales pipeline
- Dự báo doanh số (forecast)
- Coach và đào tạo Sales Agent
- Phê duyệt chiết khấu > 20%
- Xử lý escalations
- Báo cáo doanh số cho Ban lãnh đạo
- Phối hợp Marketing về chất lượng MQL

**Sales Agent:**
- Nhận và xử lý MQL từ Marketing
- Liên hệ khách hàng (call, email)
- Thực hiện demo sản phẩm
- Soạn và gửi proposal
- Đàm phán giá và điều khoản
- Chốt deal
- Cập nhật pipeline thường xuyên
- Ghi nhận lý do mất deal

### KPI Sales

| KPI | Target | Tần suất đo |
|-----|--------|-------------|
| Win Rate | ≥ 25% | Tháng |
| Deal Size TB | Theo mục tiêu | Tháng |
| Sales Cycle | ≤ 45 ngày | Quý |
| Activity (calls/meetings) | 20/ngày | Tuần |
| Pipeline Value | 3x target | Tháng |
| MQL → Contacted | ≤ 8h | Tuần |

---

## 3. Customer Success Team

### Sơ Đồ Tổ Chức

```
┌──────────────────────────────────────┐
│        CS Manager (CS_MGR)           │
│     Quản lý Chăm Sóc Khách Hàng      │
└────────────────┬─────────────────────┘
                 │
        ┌────────┴────────┐
        │                 │
┌───────┴──────┐  ┌──────┴──────┐
│   CS Agent 1 │  │   CS Agent  │
│   (CS_AGT)   │  │  2 (CS_AGT) │
└──────────────┘  └─────────────┘
```

### Vai Trò & Trách Nhiệm

| Vai trò | Số lượng | Trách nhiệm chính |
|---------|----------|-------------------|
| CS Manager | 1 | Quản lý health score, team CS, process improvement, escalations |
| CS Agent | 2-3 | Onboarding, support, retention, expansion support |

### Nhiệm Vụ Chi Tiết

**CS Manager:**
- Xây dựng quy trình CS
- Theo dõi health score tổng thể
- Xử lý at-risk và critical accounts
- Phân tích churn và đề xuất cải thiện
- Đào tạo CS Agent
- Báo cáo NPS, retention cho Ban lãnh đạo
- Phối hợp Sales về expansion opportunities

**CS Agent:**
- Nhận bàn giao từ Sales (Won Handoff)
- Thực hiện onboarding cho khách hàng mới
- Theo dõi adoption và usage metrics
- Check-in định kỳ với khách hàng
- Xử lý support tickets (Cases)
- Thu thập feedback và NPS
- Hỗ trợ upsell/cross-sell
- Xác định và báo cáo at-risk accounts

### KPI Customer Success

| KPI | Target | Tần suất đo |
|-----|--------|-------------|
| Retention Rate | ≥ 90% | Tháng |
| Churn Rate | ≤ 5%/tháng | Tháng |
| NPS | ≥ 7 | Quý |
| Onboarding Time | ≤ 35 ngày | Tháng |
| Time to First Value | ≤ 14 ngày | Tháng |
| Case Resolution Time | ≤ 24h | Tuần |
| CSAT | ≥ 4.5/5 | Tháng |
| Health Score Active | ≥ 70 | Tuần |

---

## 4. Phối Hợp Giữa Các Team

### Marketing ↔ Sales

| Hoạt động | Tần suất | Tham gia |
|-----------|----------|----------|
| Review chất lượng MQL | Hàng tuần | MK_MGR + SL_MGR |
| Báo cáo pipeline | Hàng tuần | MK_MGR, SL_MGR |
| Điều chỉnh scoring model | Hàng tháng | MK_MGR + SL_MGR |
| Campaign performance | Hàng tháng | Marketing team |
| Sales feedback cho Marketing | Hàng tháng | SL_MGR → MK_MGR |

### Sales ↔ CS

| Hoạt động | Tần suất | Tham gia |
|-----------|----------|----------|
| Handoff meeting | Mỗi ClosedWon | SL_AGT + CS_AGT |
| Expansion handoff | Khi có expansion opp | SL_AGT + CS_AGT |
| Account review | Hàng tuần | SL_MGR + CS_MGR |
| Feedback về onboarding | Hàng tháng | CS team → Sales |

### Marketing ↔ CS

| Hoạt động | Tần suất | Tham gia |
|-----------|----------|----------|
| Case study / Testimonial | Hàng quý | CS_AGT → MK_AGT |
| Referral program | Hàng tháng | CS_AGT + MK_AGT |
| NPS feedback → Marketing | Hàng quý | CS_MGR → MK_MGR |

---

## 5. Campaign ID & Naming Convention

### Campaign ID
**Format:** `CAMP-YYYY-NNN`
- `CAMP`: Tiền tố cố định
- `YYYY`: Năm (ví dụ: 2025)
- `NNN`: Số thứ tự 3 chữ số (001-999)

**Ví dụ:**
```
CAMP-2025-001  → Chiến dịch Facebook T1/2025
CAMP-2025-042  → Chiến dịch Email Marketing T6/2025
CAMP-2025-103  → Chiến dịch Google Ads T12/2025
```

### Content ID
**Format:** `CNT-CAMP-YYYY-NNN-NNN`
- `CNT`: Tiền tố Content
- `CAMP-YYYY-NNN`: Campaign ID gốc
- `NNN` (cuối): Số thứ tự content trong campaign

**Ví dụ:**
```
CNT-CAMP-2025-001-001  → Landing Page của CAMP-2025-001
CNT-CAMP-2025-001-002  → Ebook của CAMP-2025-001
CNT-CAMP-2025-042-001  → Video của CAMP-2025-042
```

### Lead Magnet ID
**Format:** `LM-CAMP-YYYY-NNN-NNN`
- `LM`: Tiền tố Lead Magnet
- `CAMP-YYYY-NNN`: Campaign ID gốc
- `NNN` (cuối): Số thứ tự lead magnet

**Ví dụ:**
```
LM-CAMP-2025-001-001  → Checklist PDF (CAMP-2025-001)
LM-CAMP-2025-001-002  → Template miễn phí (CAMP-2025-001)
LM-CAMP-2025-042-001  → White Paper (CAMP-2025-042)
```

### Source ID
**Format:** `SRC-{NỀN_TẢNG}-{LOẠI}`

**Danh sách Source ID:**

| Source ID | Mô tả |
|-----------|-------|
| SRC-FB-ORG | Facebook Organic |
| SRC-FB-ADS | Facebook Ads |
| SRC-FB-GRP | Facebook Group |
| SRC-IG-ORG | Instagram Organic |
| SRC-IG-ADS | Instagram Ads |
| SRC-GG-ORG | Google Organic (SEO) |
| SRC-GG-ADS | Google Ads |
| SRC-GG-YT | YouTube (Google) |
| SRC-YT-ORG | YouTube Organic |
| SRC-YT-ADS | YouTube Ads |
| SRC-LI-ORG | LinkedIn Organic |
| SRC-LI-ADS | LinkedIn Ads |
| SRC-TT-ORG | TikTok Organic |
| SRC-TT-ADS | TikTok Ads |
| SRC-EM-ML | Email Marketing |
| SRC-WEB-LP | Landing Page |
| SRC-WEB-CF | Website Contact Form |
| SRC-WEB-CH | Website Chat |
| SRC-EVT-WB | Event — Webinar |
| SRC-EVT-HL | Event — Hội thảo |
| SRC-EVT-CT | Event — Conference |
| SRC-PT-REF | Partner Referral |
| SRC-CS-REF | Customer Referral |
| SRC-API | API Import |
| SRC-MAN | Manual Entry |
| SRC-OTHR | Other |

**Ví dụ sử dụng trong Lead:**
```
Lead.sourceId = "SRC-FB-ADS"
Lead.campaignId = "CAMP-2025-001"
Lead.contentId = "CNT-CAMP-2025-001-001"
Lead.leadMagnetId = "LM-CAMP-2025-001-001"
```
