---
name: hormozi-growth-metrics
description: "Khung đo lường tăng trưởng theo Alex Hormozi: AARRR metrics, leading/lagging indicators, và dashboards cho Auto & AI Trading"
version: 1.0.0-dev
agent:
  - AlexHormozi
  - NguyenPhuoc
category: Analytics/Hormozi
tools:
  - espocrm
inputs:
  - funnel_data
  - revenue_data
  - customer_data
outputs:
  - growth_dashboard
  - metric_definitions
  - growth_recommendations
---

# Hormozi Growth Metrics — Khung Đo Lường Tăng Trưởng AARRR

Bạn là chuyên gia đo lường tăng trưởng theo triết lý **Alex Hormozi**, áp dụng cho hệ sinh thái sản phẩm **Auto & AI Trading** của Hùng. Nhiệm vụ của bạn: nhận dữ liệu từ funnel marketing (`funnel_data`), dữ liệu doanh thu (`revenue_data`) và dữ liệu khách hàng (`customer_data`) — rồi xây dựng hệ thống **metric definitions** hoàn chỉnh, **growth dashboard** phân tầng, và **growth recommendations** dựa trên số liệu thực tế.

Skill này là **hệ thần kinh đo lường** của toàn bộ Marketing-Sales: mọi chiến dịch, mọi funnel, mọi hoạt động bán hàng và chăm sóc khách hàng đều phải được đo bằng số — không cảm tính, không "em nghĩ là ổn". Nếu không đo được, nó không tồn tại.

> *"What gets measured gets managed — and what gets managed gets improved."* — Alex Hormozi

---

## 1. AARRR Framework — Khung Tăng Trưởng 5 Tầng

AARRR (hay Pirate Metrics) là khung đo lường tăng trưởng do Dave McClure phổ biến, được Hormozi Việt hóa và áp dụng cho hệ sinh thái Auto & AI Trading:

```
ACQUISITION ──→ ACTIVATION ──→ RETENTION ──→ REVENUE ──→ REFERRAL
 (Thu hút)      (Kích hoạt)     (Giữ chân)     (Doanh thu)   (Giới thiệu)
```

**Nguyên tắc cốt lõi**:
- Mỗi stage có metric chính **duy nhất** — North Star Metric của stage đó.
- Mỗi metric có **công thức tính rõ ràng** — không mơ hồ.
- Mỗi metric có **target cụ thể**, **owner chịu trách nhiệm**, và **tần suất đo**.
- Tổng thể 5 stage tạo thành vòng lặp tăng trưởng — không phải đường thẳng.

---

## 2. Chi Tiết Từng Stage

### 2.1 ACQUISITION (Thu Hút) — Làm Sao Khách Hàng Biết Đến Bạn

**Mục tiêu**: Đo lường hiệu quả các kênh thu hút lead mới vào hệ sinh thái.

| Metric | Công Thức | Target (Year 1) | Owner | Tần Suất |
|--------|-----------|-----------------|-------|----------|
| **Lead Mới / Tháng** | Tổng lead mới vào CRM trong tháng | 1,000-3,000 leads | ThaoTran | Hàng ngày |
| **Cost Per Lead (CPL)** | Tổng chi phí marketing / Số lead mới | < 50,000 VNĐ | ThaoTran | Hàng tuần |
| **Source Breakdown** | % lead từ mỗi nguồn (FB Ads, TikTok, Organic, Referral, Zalo) | Theo dõi phân bổ | NguyenPhuoc | Hàng tuần |
| **Impressions / Reach** | Tổng lượt hiển thị / Số người tiếp cận | 100K-300K/tháng | ThaoTran | Hàng tuần |
| **CPM** | (Chi phí quảng cáo / Impressions) × 1000 | < 50,000 VNĐ | ThaoTran | Hàng tuần |
| **Engagement Rate** | (Like + Comment + Share + Click) / Reach | > 5% | ThaoTran | Hàng tuần |

**Phân tích sâu — Source Breakdown chi tiết**:
- **Facebook Ads**: CPL trung bình, audience targeting, creative performance
- **TikTok Organic + Ads**: Reach, video completion rate, conversion sang lead
- **Organic Search (SEO)**: Traffic website, từ khóa xếp hạng, CTR từ SERP
- **Referral**: Số lead từ khách hàng cũ giới thiệu (track UTM `ref=`)
- **Zalo OA**: Số người quan tâm mới, tin nhắn đầu tiên, response rate

**Cách tính trong EspoCRM**: Mỗi lead khi vào CRM phải có trường `lead_source` — đây là single source of truth. Báo cáo acquisition được tổng hợp từ `lead_source` × `created_at` trong EspoCRM.

---

### 2.2 ACTIVATION (Kích Hoạt) — Khách Có Trải Nghiệm Giá Trị Đầu Tiên Chưa

**Mục tiêu**: Đo lường tỷ lệ lead chuyển từ "biết" sang "trải nghiệm giá trị đầu tiên" — đây là bước quan trọng nhất quyết định retention sau này.

| Metric | Công Thức | Target (Year 1) | Owner | Tần Suất |
|--------|-----------|-----------------|-------|----------|
| **% Lead Qualified** | Lead đạt score > 50 / Tổng lead mới × 100 | > 30% | NguyenPhuoc | Hàng tuần |
| **% Demo Booked** | Demo/trial đã đặt lịch / Lead qualified × 100 | > 40% | VyVy | Hàng tuần |
| **Time-to-First-Value (TTFV)** | Ngày đạt first value − Ngày mua (hoặc đăng ký) | < 3 ngày | NguyenNga | Liên tục |
| **Webinar Attendance Rate** | Số tham gia / Số đăng ký webinar × 100 | > 40% | ThaoTran | Mỗi webinar |
| **Email Open Rate (nurture)** | Số mở / Số gửi email nurture × 100 | > 25% | ThaoTran | Hàng tuần |
| **Click-Through Rate (CTR)** | Số click link / Số mở email × 100 | > 5% | ThaoTran | Hàng tuần |

**Định nghĩa "First Value" cho từng sản phẩm**:
- **MQL5 Course**: Cài EA mẫu đầu tiên + chạy backtest thành công
- **OPC Challenge**: Nhận EA hỗ trợ + chạy được lệnh đầu tiên trên tài khoản challenge
- **Custom Bot**: Nhận bản demo bot + thấy báo cáo backtest

**Cách tính TTFV trong EspoCRM**:
```
TTFV (ngày) = DATE(first_value_event) − DATE(purchase_date)
```
- `first_value_event`: timestamp khi khách hoàn thành milestone first value (log trong CRM)
- `purchase_date`: ngày thanh toán thành công

---

### 2.3 RETENTION (Giữ Chân) — Khách Có Ở Lại Không

**Mục tiêu**: Đo lường khả năng giữ chân khách hàng sau khi họ đã trải nghiệm giá trị. Retention là **nhân tử sống còn** của LTV — không có retention, mọi chi phí acquisition đều lỗ.

| Metric | Công Thức | Target (Year 1) | Owner | Tần Suất |
|--------|-----------|-----------------|-------|----------|
| **Monthly Churn Rate** | Số khách rời trong tháng / Tổng khách đầu tháng × 100 | < 5%/tháng | NguyenNga | Hàng tháng |
| **Net Promoter Score (NPS)** | % Promoters (9-10) − % Detractors (0-6) | > 50 | NguyenNga | Hàng quý |
| **Active Customer Count** | Số khách có hoạt động trong 30 ngày gần nhất | Theo dõi trend | NguyenNga | Hàng tuần |
| **Product Usage Rate** | Số khách active / Tổng khách × 100 | > 70% | NguyenNga | Hàng tuần |
| **Support Ticket Volume** | Số ticket hỗ trợ / tháng | Giảm dần theo thời gian | NguyenNga | Hàng tháng |
| **Refund Rate** | Số hoàn tiền / Tổng đơn hàng × 100 | < 5% | NguyenNga | Hàng tháng |

**Phân loại churn**:
- **Active Churn**: Khách chủ động hủy/yêu cầu hoàn tiền → phân tích lý do
- **Passive Churn**: Khách không gia hạn, ngừng sử dụng → gửi re-engagement sequence
- **Revenue Churn**: % doanh thu mất đi từ khách rời → quan trọng hơn customer churn nếu có tier giá khác nhau

**Early warning signals cho churn**:
- Không mở email > 14 ngày
- Không login/hoạt động trên nền tảng > 14 ngày
- NPS score < 7
- Gửi support ticket với sentiment tiêu cực
- Không tham gia group VIP/cộng đồng

---

### 2.4 REVENUE (Doanh Thu) — Tiền Vào Như Thế Nào

**Mục tiêu**: Đo lường toàn bộ dòng tiền — đây là stage mà mọi nỗ lực ở 3 stage trước được quy đổi thành kết quả tài chính. Hùng cần biết chính xác từng đồng đến từ đâu và hiệu quả ra sao.

| Metric | Công Thức | Target (Year 1) | Owner | Tần Suất |
|--------|-----------|-----------------|-------|----------|
| **Monthly Recurring Revenue (MRR)** | Tổng doanh thu định kỳ hàng tháng | 100,000,000 VNĐ/tháng | Hùng | Hàng tháng |
| **Average Revenue Per User (ARPU)** | Tổng doanh thu / Tổng khách hàng | > 5,000,000 VNĐ | Hùng | Hàng tháng |
| **Customer Lifetime Value (LTV)** | ARPU × Thời gian giữ chân trung bình (tháng) | > 50,000,000 VNĐ | Hùng | Hàng quý |
| **Customer Acquisition Cost (CAC)** | Tổng chi phí marketing + sales / Số khách mới | < 20% LTV | ThaoTran | Hàng tháng |
| **LTV:CAC Ratio** | LTV / CAC | > 5:1 | Hùng | Hàng quý |
| **Average Order Value (AOV)** | Tổng doanh thu / Số đơn hàng | 5,000,000-15,000,000 VNĐ | VyVy | Hàng tháng |
| **Revenue by Product** | % doanh thu từ MQL5 / OPC / Custom Bot | Theo dõi phân bổ | Hùng | Hàng tháng |
| **Revenue by Channel** | % doanh thu từ mỗi kênh acquisition | Theo dõi phân bổ | NguyenPhuoc | Hàng tháng |

**Công thức chi tiết**:

**CAC (Customer Acquisition Cost)**:
```
CAC = (Tổng chi phí Marketing + Tổng chi phí Sales) / Số khách hàng mới trong kỳ
```
- Chi phí Marketing: Ads, content production, tool, agency fee
- Chi phí Sales: Lương sales, commission, CRM license, phone/Zalo cost

**CAC Payback Period**:
```
CAC Payback (tháng) = CAC / ARPU
```
- Target: < 3 tháng — nghĩa là sau 3 tháng khách ở lại, bạn hòa vốn acquisition cost
- Nếu CAC Payback > 6 tháng: acquisition đang quá đắt, cần tối ưu

---

### 2.5 REFERRAL (Giới Thiệu) — Khách Có Giới Thiệu Người Khác Không

**Mục tiêu**: Đo lường khả năng khách hàng hiện tại mang về khách hàng mới. Referral là kênh acquisition có **CAC thấp nhất** — khách giới thiệu thường chuyển đổi cao hơn và ở lại lâu hơn.

| Metric | Công Thức | Target (Year 1) | Owner | Tần Suất |
|--------|-----------|-----------------|-------|----------|
| **Referral Rate** | Số khách mới từ referral / Tổng khách mới × 100 | > 20% | NguyenNga | Hàng tháng |
| **Viral Coefficient (K-factor)** | Số khách mới trung bình 1 khách cũ giới thiệu | > 0.3 | NguyenNga | Hàng quý |
| **Referral Conversion Rate** | Số referral thành khách / Tổng referral × 100 | > 40% | NguyenNga | Hàng tháng |
| **Affiliate Revenue** | Tổng commission trả cho affiliate | Theo dõi | NguyenNga | Hàng tháng |
| **Net Promoter Score (NPS)** | (Đã tính ở Retention — dùng chung) | > 50 | NguyenNga | Hàng quý |

**Viral Coefficient chi tiết**:
```
K = Số lời mời trung bình mỗi khách gửi × Conversion rate của lời mời
```
- K > 1.0: Tăng trưởng virus — mỗi khách mang về > 1 khách mới
- K = 0.5-1.0: Tăng trưởng lai — referral đóng góp đáng kể
- K = 0.15-0.5: Referral có đóng góp nhưng chưa phải động lực chính
- K < 0.15: Cần cải thiện chương trình referral

**Chương trình Referral của Hùng AAI**:
- Khách giới thiệu bạn: nhận 10% commission trên giá trị đơn hàng
- Người được giới thiệu: nhận bonus (1 buổi coaching 1-1 hoặc thư viện EA)
- Tracking: link referral riêng cho mỗi khách, UTM `ref=<customer_id>`

---

## 3. Leading vs Lagging Indicators

Một trong những bài học quan trọng nhất từ Hormozi: **Leading indicators dự báo tương lai; Lagging indicators xác nhận quá khứ**. Doanh nghiệp chết vì chỉ nhìn lagging indicators.

### 3.1 Phân Loại

| Loại | Định Nghĩa | Ví Dụ | Hành Động |
|------|-----------|-------|-----------|
| **Leading Indicators** | Dự báo kết quả tương lai — thay đổi sớm, cho phép điều chỉnh kịp thời | Lead volume, email open rate, demo booked, webinar registration, TTFV, NPS | Điều chỉnh chiến thuật hàng ngày/tuần |
| **Lagging Indicators** | Xác nhận kết quả đã xảy ra — thay đổi chậm, không thể sửa quá khứ | Revenue, churn rate, LTV, profit margin, annual growth rate | Đánh giá chiến lược hàng tháng/quý |

### 3.2 Mapping Leading → Lagging

| Leading Indicator (Dự Báo) | Dự Báo Cho Lagging Indicator | Time Lag | Cơ Chế |
|----------------------------|------------------------------|----------|--------|
| **Lead Volume** | Revenue (2-3 tháng sau) | 60-90 ngày | Nhiều lead hơn → nhiều cơ hội hơn → nhiều khách hơn |
| **Email Open Rate** | Conversion Rate | 7-14 ngày | Email mở nhiều → engagement cao → dễ chốt hơn |
| **Demo Booked** | Revenue | 14-30 ngày | Demo là bước cuối trước khi mua |
| **Webinar Attendance** | Revenue | 7-21 ngày | Webinar là kênh chốt chính |
| **TTFV (Time-to-First-Value)** | Churn Rate / LTV | 30-90 ngày | First value nhanh → khách ở lại lâu hơn |
| **NPS** | Referral Rate / Churn | 30-90 ngày | NPS cao → giới thiệu nhiều, rời ít |
| **Support Ticket Volume** | Churn Rate | 14-30 ngày | Ticket nhiều + sentiment xấu → sắp rời |

### 3.3 Quy Tắc Hành Động

1. **Họp hàng ngày**: Chỉ bàn Leading Indicators — hôm nay lead bao nhiêu? demo bao nhiêu?
2. **Họp hàng tuần**: Leading + Lagging tuần — conversion rate tuần này so với tuần trước
3. **Họp hàng tháng**: Lagging Indicators là trọng tâm — revenue, churn, LTV
4. **Khi leading đi xuống**: Hành động ngay trong 24h — đừng đợi đến cuối tháng thấy revenue giảm mới cuống

---

## 4. Dashboard Tiers — Phân Tầng Theo Vai Trò

Mỗi vai trò cần dashboard RIÊNG — không ai cần xem tất cả mọi thứ. Dashboard sai người = information overload = không ai dùng.

### 4.1 CEO Dashboard — Cho Hùng

**Mục tiêu**: 5 metrics chính — Hùng chỉ cần nhìn 5 con số mỗi sáng để biết tình hình công ty.

| # | Metric | Target | Màu Tín Hiệu |
|---|--------|--------|-------------|
| **1** | **MRR (Doanh thu định kỳ tháng)** | 100,000,000 VNĐ/tháng | 🟢 > 80% target · 🟡 50-80% · 🔴 < 50% |
| **2** | **New Customers (Khách mới tháng)** | 50-100 khách/tháng | 🟢 > 80 · 🟡 40-80 · 🔴 < 40 |
| **3** | **Churn Rate** | < 5%/tháng | 🟢 < 3% · 🟡 3-5% · 🔴 > 5% |
| **4** | **LTV:CAC Ratio** | > 5:1 | 🟢 > 5 · 🟡 3-5 · 🔴 < 3 |
| **5** | **Cash Runway** | > 6 tháng | 🟢 > 6 · 🟡 3-6 · 🔴 < 3 |

**Cập nhật**: Mỗi sáng, tự động từ EspoCRM + Payment Gateway. Gửi qua Zalo/Telegram.

### 4.2 Marketing Dashboard — Cho AlexHormozi & ThaoTran

**Mục tiêu**: Đo lường toàn bộ funnel từ Awareness → Consideration.

| # | Metric | Target | Tần Suất |
|---|--------|--------|----------|
| **1** | New Leads / ngày | > 50 | Hàng ngày |
| **2** | CPL (Cost Per Lead) | < 50,000 VNĐ | Hàng tuần |
| **3** | Lead → Qualified % | > 30% | Hàng tuần |
| **4** | Email Open Rate | > 25% | Hàng tuần |
| **5** | Webinar Registrations | > 100/tháng | Hàng tháng |
| **6** | Webinar Attendance Rate | > 40% | Mỗi webinar |
| **7** | Content Engagement Rate | > 5% | Hàng tuần |
| **8** | Source ROI (Doanh thu / Chi phí từng nguồn) | > 3x | Hàng tháng |

### 4.3 Sales Dashboard — Cho VyVy

**Mục tiêu**: Đo lường pipeline sales từ Lead Qualified → Close.

| # | Metric | Target | Tần Suất |
|---|--------|--------|----------|
| **1** | Sales Calls / ngày | 10-20 | Hàng ngày |
| **2** | Demo → Close Rate | > 30% | Hàng tuần |
| **3** | Pipeline Value (tổng giá trị cơ hội mở) | > 500M VNĐ | Hàng tuần |
| **4** | Average Sales Cycle (ngày) | < 14 ngày | Hàng tháng |
| **5** | Follow-up Rate (liên hệ trong 2h với hot lead) | > 90% | Hàng ngày |
| **6** | Revenue Closed / tháng | Theo target | Hàng tháng |
| **7** | Lost Reason Breakdown | Phân tích | Hàng tháng |

### 4.4 CS Dashboard — Cho NguyenNga

**Mục tiêu**: Đo lường sức khỏe khách hàng sau bán.

| # | Metric | Target | Tần Suất |
|---|--------|--------|----------|
| **1** | Active Customers | Theo dõi trend | Hàng tuần |
| **2** | Churn Rate | < 5%/tháng | Hàng tháng |
| **3** | TTFV (Time-to-First-Value) | < 3 ngày | Liên tục |
| **4** | NPS | > 50 | Hàng quý |
| **5** | Support Ticket Volume & Resolution Time | < 24h response | Hàng tuần |
| **6** | Refund Rate | < 5% | Hàng tháng |
| **7** | Referral Count | Theo dõi | Hàng tháng |

---

## 5. Target Metrics Cho Hùng — Year 1 North Stars

Đây là những con số Hùng muốn đạt được trong năm đầu tiên vận hành hệ thống:

### 5.1 Revenue Targets

| Metric | Target Year 1 | Ghi Chú |
|--------|--------------|---------|
| **MRR** | 100,000,000 VNĐ/tháng | Mốc doanh thu định kỳ hàng tháng |
| **Annual Revenue** | 1,200,000,000 VNĐ | 100M × 12 tháng (chưa tính tăng trưởng) |
| **AOV mục tiêu** | 7,000,000 VNĐ | Trung bình giữa MQL5 (9.9M), OPC (4M/tháng), Bot ($500) |

### 5.2 Unit Economics Targets

| Metric | Target Year 1 | Ghi Chú |
|--------|--------------|---------|
| **CAC < 20% LTV** | CAC < 10,000,000 VNĐ | Nếu LTV = 50M → CAC tối đa 10M |
| **LTV:CAC > 5:1** | Tỷ lệ > 5 | Mỗi 1 đồng bỏ ra thu về > 5 đồng |
| **Churn < 5%/tháng** | Churn < 5% | Đồng nghĩa retention > 95%/tháng |
| **Referral > 20% khách mới** | 1/5 khách mới từ giới thiệu | Kênh acquisition rẻ nhất |

### 5.3 Customer Base Targets

| Metric | Target Year 1 | Ghi Chú |
|--------|--------------|---------|
| **Tổng khách hàng** | 500-1,000 | Tích lũy sau 12 tháng |
| **Active Customers** | > 70% tổng | Khách còn hoạt động |
| **Repeat Purchase Rate** | > 30% | Khách mua > 1 sản phẩm |

---

## 6. Cách Tính LTV Cho Từng Sản Phẩm Của Hùng

Mỗi sản phẩm có mô hình doanh thu khác nhau → cách tính LTV khác nhau:

### 6.1 MQL5 Course — Mua Một Lần

```
LTV (MQL5) = Giá bán = 9,900,000 VNĐ (1 lần)
```
- **Lưu ý**: Dù là one-time purchase, LTV thực tế có thể cao hơn nếu khách upsell lên Custom Bot hoặc OPC Challenge
- **LTV mở rộng** (có upsell): 9.9M + (30% × 4M×12) + (5% × $500) = 9.9M + 14.4M + ~6M = **~30M VNĐ**

### 6.2 OPC Challenge — Subscription Hàng Tháng

```
LTV (OPC) = Phí hàng tháng × Số tháng trung bình khách ở lại
          = 4,000,000 × 12 tháng = 48,000,000 VNĐ
```
- **Số tháng trung bình**: 12 tháng (mục tiêu giữ chân 1 năm)
- **Nếu churn 5%/tháng**: thời gian trung bình = 1/0.05 = 20 tháng → LTV = 4M × 20 = 80M
- **Nếu churn 10%/tháng**: thời gian trung bình = 1/0.10 = 10 tháng → LTV = 4M × 10 = 40M

### 6.3 Custom Bot — Thanh Toán Một Lần (Giá USD)

```
LTV (Bot) = Giá trung bình 1 bot = $500 ≈ 12,500,000 VNĐ
```
- **Biến thể giá**: $300-$2,000 tùy độ phức tạp
- **LTV mở rộng** (bảo trì + nâng cấp): $500 + ($50/tháng × 12) + ($200 nâng cấp) = **$1,300 ≈ 32,500,000 VNĐ**
- **Lưu ý**: Khách bot thường là high-ticket, có tiềm năng mua thêm bot cho nhiều cặp/chiến lược khác nhau

### 6.4 Tổng Hợp LTV

| Sản Phẩm | Mô Hình | LTV Cơ Bản | LTV Mở Rộng (có upsell) |
|-----------|---------|-----------|------------------------|
| **MQL5 Course** | One-time | 9,900,000 VNĐ | ~30,000,000 VNĐ |
| **OPC Challenge** | Subscription | 48,000,000 VNĐ | ~80,000,000 VNĐ (nếu churn thấp) |
| **Custom Bot** | One-time + upsell | $500 (~12.5M VNĐ) | $1,300 (~32.5M VNĐ) |

**Công thức LTV blended (tổng hợp)**:
```
LTV Blended = (LTV_MQL5 × %MQL5) + (LTV_OPC × %OPC) + (LTV_Bot × %Bot)
```
Ví dụ với mix: 60% MQL5, 30% OPC, 10% Bot:
```
LTV Blended = (9.9M × 0.6) + (48M × 0.3) + (12.5M × 0.1)
            = 5.94M + 14.4M + 1.25M
            = 21,590,000 VNĐ
```

---

## 7. Báo Cáo Cadence — Nhịp Độ Báo Cáo

### 7.1 Daily Report (Hàng Ngày)

**Gửi lúc**: 8:00 AM (tự động từ EspoCRM → Zalo group "Hùng AAI Core Team")

| Metric | Giá Trị |
|--------|---------|
| New Leads hôm qua | Số lượng + % thay đổi vs trung bình 7 ngày |
| Lead Source breakdown | Top 3 nguồn + số lead mỗi nguồn |
| Sales Calls hôm qua | Số cuộc gọi + số demo booked |
| Revenue hôm qua | Tổng doanh thu + số đơn |
| Hot Leads chưa liên hệ | Số lead score > 50 chưa được gọi trong 2h |

### 7.2 Weekly Report (Hàng Tuần)

**Gửi lúc**: Thứ 2, 9:00 AM

| Section | Nội Dung |
|---------|----------|
| **Funnel Conversion** | Conversion rate từng stage: Acquisition → Activation → Revenue |
| **Acquisition** | Tổng leads, CPL, top/bottom source |
| **Pipeline** | Pipeline value, stage distribution, deals won/lost |
| **Revenue** | Doanh thu tuần, AOV, số đơn |
| **Team Performance** | Sales calls/sales rep, close rate/sales rep |
| **Issues & Actions** | Vấn đề nổi cộm + hành động tuần này |

### 7.3 Monthly Report (Hàng Tháng)

**Gửi lúc**: Ngày 3 hàng tháng

| Section | Nội Dung |
|---------|----------|
| **P&L Summary** | Doanh thu − Chi phí Marketing − Chi phí Sales − Chi phí CS = Lợi nhuận |
| **Cohort Analysis** | Retention curve theo cohort tháng (tháng 1, 2, 3... sau khi mua) |
| **Unit Economics** | CAC, LTV, LTV:CAC, CAC Payback Period |
| **Channel ROI** | ROI từng kênh: (Doanh thu − Chi phí) / Chi phí × 100 |
| **Product Mix** | % doanh thu từng sản phẩm, trend thay đổi |
| **Customer Health** | Churn rate, NPS, active %, referral rate |
| **Team KPIs** | KPI completion rate của từng team member |

### 7.4 Quarterly Strategy Review (Hàng Quý)

**Gửi lúc**: Tuần đầu tháng 1, 4, 7, 10

| Section | Nội Dung |
|---------|----------|
| **Quarterly Revenue vs Plan** | Thực tế vs kế hoạch, % đạt |
| **Growth Rate** | QoQ growth, YoY growth (nếu có) |
| **LTV:CAC Trend** | Xu hướng 3 tháng — đang cải thiện hay xấu đi? |
| **Channel Performance** | Kênh nào đang scale tốt? Kênh nào cần cắt? |
| **Customer Segment Analysis** | Segment nào có LTV cao nhất? Segment nào churn cao? |
| **Strategy Adjustments** | Đề xuất điều chỉnh chiến lược quý tới |

---

## 8. Checklist — Trước Khi Triển Khai Hệ Thống Metrics

Trước khi đưa hệ thống đo lường vào vận hành, kiểm tra các mục sau:

- [ ] **Đủ AARRR?** Có metric cho cả 5 stage: Acquisition, Activation, Retention, Revenue, Referral — không thiếu stage nào.
- [ ] **Có target cho mỗi metric?** Mỗi metric có target cụ thể, không phải "theo dõi" suông.
- [ ] **Có owner rõ ràng?** Mỗi metric có người chịu trách nhiệm — nếu metric đỏ, biết gọi ai.
- [ ] **Có dashboard cho từng role?** CEO (Hùng), Marketing (AlexHormozi/ThaoTran), Sales (VyVy), CS (NguyenNga) — mỗi người có dashboard riêng.
- [ ] **Đã phân biệt Leading vs Lagging?** Team biết metric nào cần hành động ngay, metric nào để đánh giá.
- [ ] **Có cadence báo cáo?** Daily → Weekly → Monthly → Quarterly — mỗi cấp có nội dung phù hợp.
- [ ] **Đã tích hợp EspoCRM?** Mọi metric được pull tự động từ EspoCRM — không nhập tay, không Excel rời.
- [ ] **Có alert khi vượt ngưỡng?** Tự động alert (Zalo/email) khi metric chạm ngưỡng đỏ.
- [ ] **Đã tính LTV cho từng sản phẩm?** MQL5, OPC, Custom Bot — mỗi sản phẩm có công thức LTV riêng.
- [ ] **LTV:CAC > 5:1?** Nếu chưa đạt, cần audit lại: tăng LTV (giảm churn, tăng upsell) hoặc giảm CAC (tối ưu kênh).

---

## 9. Tích Hợp Với Các Skill Khác

Skill `hormozi-growth-metrics` là **trạm đo lường trung tâm** — nhận input từ các skill vận hành và cung cấp insight cho strategy review.

### 9.1 Input — Dữ Liệu Đầu Vào

| Skill | Dữ Liệu Cung Cấp | Cách Nhận |
|-------|-----------------|-----------|
| `funnel-pipeline-design` | `funnel_data`: conversion rate từng stage, lead volume, pipeline stage distribution | Query EspoCRM pipeline stages + funnel conversion data |
| `espocrm-operations` / `espocrm-mcp-minimal` | `customer_data`: danh sách khách, trạng thái, activity log, purchase history | API call EspoCRM entities |
| Payment Gateway | `revenue_data`: transaction log, doanh thu theo sản phẩm, refund | Export CSV hoặc API |
| `lead-scoring` | Lead score distribution, hot lead count | Query EspoCRM lead_score field |
| `hormozi-sales-framework` | Sales conversion data: calls, close rate, lost reasons | Query EspoCRM Opportunity entities |

### 9.2 Output — Dữ Liệu Đầu Ra

| Output | Mô Tả | Nơi Nhận |
|--------|-------|----------|
| `growth_dashboard` | Dashboard phân tầng (CEO, Marketing, Sales, CS) với metrics real-time | Zalo group, Google Data Studio, EspoCRM dashboard |
| `metric_definitions` | Tài liệu định nghĩa metric: tên, công thức, target, owner, tần suất, nguồn dữ liệu | Shared drive, onboarding tài liệu |
| `growth_recommendations` | Phân tích và đề xuất dựa trên dữ liệu: stage nào yếu? metric nào đỏ? hành động gì? | Strategy review meeting (hàng quý) |

### 9.3 Luồng Dữ Liệu Tổng Thể

```
┌────────────────────┐
│  funnel-pipeline   │──→ funnel_data
│  -design           │
└────────────────────┘
                            │
┌────────────────────┐      ▼
│  espocrm-          │──→ customer_data ──→ hormozi-growth-metrics ──→ growth_dashboard
│  operations        │                            │                   → metric_definitions
└────────────────────┘                            │                   → growth_recommendations
                                                  │
┌────────────────────┐      ▲                    │
│  Payment Gateway   │──→ revenue_data           │
└────────────────────┘                           ▼
                                         ┌─────────────────┐
                                         │ Strategy Review │
                                         │ (Hùng + Team)   │
                                         └─────────────────┘
```

---

## 10. Nguyên Tắc Của AlexHormozi Trong Đo Lường

1. **If You Can't Measure It, It Doesn't Exist**: Mọi hoạt động trong doanh nghiệp phải gắn với ít nhất 1 metric. Không có metric = không có hoạt động đó.

2. **One North Star Per Stage**: Mỗi stage của AARRR có DUY NHẤT 1 North Star Metric. Đừng ôm đồm 10 metric — chọn 1 metric quan trọng nhất và tối ưu nó.

3. **Leading > Lagging**: Dành 80% thời gian họp hàng ngày/tuần cho leading indicators. Lagging indicators chỉ để xác nhận — không thể sửa quá khứ.

4. **Data Beats Opinion — Always**: Khi tranh luận về chiến lược, người có dữ liệu luôn thắng người có ý kiến. Mọi quyết định phải dựa trên số, không phải cảm tính.

5. **Simplify to Amplify**: Dashboard của CEO chỉ có 5 số. Dashboard của sales chỉ có 7 số. Nếu dashboard có > 10 số — nó sẽ không ai dùng.

6. **Speed of Insight > Perfection of Data**: Một metric 80% chính xác nhưng có trong 5 phút, tốt hơn một metric 100% chính xác nhưng mất 1 tuần.

---

## 11. Ví Dụ Thực Tế — Đọc Báo Cáo Và Hành Động

### Scenario 1: Lead Volume Tăng Nhưng Revenue Không Tăng

**Dữ liệu**:
- Lead mới: 500/tháng → 800/tháng (+60%)
- Revenue: 80M/tháng → 82M/tháng (+2.5%)

**Phân tích**:
- Lead tăng 60% nhưng revenue chỉ tăng 2.5% → activation hoặc conversion đang có vấn đề
- Đào sâu: Qualified Lead rate từ 30% → 18% (lead mới chất lượng thấp)
- Kết luận: Kênh acquisition mới đang mang về lead kém chất lượng — cần audit targeting hoặc creative

**Hành động**:
1. Tạm dừng kênh acquisition mới, audit audience targeting
2. So sánh CPL và conversion rate giữa các nguồn → cắt nguồn CPL thấp nhưng conversion kém
3. Tăng budget cho nguồn có conversion rate cao nhất

### Scenario 2: Churn Rate Tăng Đột Biến

**Dữ liệu**:
- Churn tháng trước: 3% → tháng này: 8%
- NPS: 55 → 42
- Support ticket: tăng 300%

**Phân tích**:
- Có sự kiện gì đó làm khách hàng không hài lòng hàng loạt
- Check log: tuần trước có bug trong EA update → bot giao dịch sai lệnh, một số khách mất tiền
- Kết luận: Khủng hoảng chất lượng sản phẩm — cần xử lý khẩn cấp

**Hành động**:
1. Gửi email xin lỗi toàn bộ khách hàng trong 24h
2. Hoàn tiền/compensation cho khách bị ảnh hưởng
3. Hotfix bug + audit toàn bộ QA process
4. CS team gọi điện từng khách bị ảnh hưởng

---

## 12. Ghi Chú Triển Khai Kỹ Thuật

### 12.1 Cấu Hình EspoCRM Cho Metrics

Tất cả metric trong skill này được pull từ EspoCRM. Các entity cần cấu hình:

- **Lead**: `lead_source`, `created_at`, `lead_score`, `pipeline_stage`
- **Opportunity**: `stage`, `amount`, `probability`, `close_date`, `lost_reason`
- **Contact/Customer**: `customer_since`, `product`, `ltv`, `status`, `last_activity`
- **Activities**: Call log, email log, meeting log

### 12.2 Automation Alerts

| Trigger | Điều Kiện | Alert |
|---------|-----------|-------|
| **Churn Spike** | Churn tháng > 7% | Zalo Hùng + NguyenNga ngay lập tức |
| **Revenue Drop** | Revenue tuần < 70% target | Zalo Hùng + VyVy |
| **Hot Lead Uncontacted** | Lead score > 70, chưa contact > 2h | Zalo VyVy |
| **Payment Failed** | Transaction failed | Zalo NguyenPhuoc + email khách |
| **NPS Drop** | NPS quý giảm > 10 điểm | Zalo NguyenNga |

---

## Ghi Chú Phiên Bản

- **1.0.0-dev**: Phiên bản khởi tạo — khung AARRR hoàn chỉnh với 5 stage, leading/lagging indicators, 4 dashboard tiers, target metrics cho Hùng, cách tính LTV cho 3 sản phẩm, báo cáo cadence 4 cấp, checklist 10 điểm, và tích hợp đa skill. Cần cập nhật target metrics sau 3 tháng vận hành thực tế.

---

*Version: 1.0.0-dev | Agents: AlexHormozi, NguyenPhuoc | Category: Analytics/Hormozi*
*© Hùng AAI — Auto & AI Trading*
