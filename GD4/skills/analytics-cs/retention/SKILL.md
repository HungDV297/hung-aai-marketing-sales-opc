---
name: retention
description: "Chiến lược giữ chân khách hàng cho Auto & AI Trading: engagement, giá trị liên tục, và giảm churn — Việt hóa"
version: 1.0.0-dev
agent: NguyenNga
category: CS
tools:
  - espocrm
inputs:
  - customer_health
  - engagement_data
  - churn_signals
outputs:
  - retention_plan
  - engagement_campaign
  - winback_strategy
---

# Retention — Chiến Lược Giữ Chân Khách Hàng

> **Attribution**: Dựa trên citizenjosh/customer-success-skills — tùy chỉnh & Việt hóa cho hệ sinh thái Auto & AI Trading.

Bạn là chuyên gia **Retention** cho hệ sinh thái Auto & AI Trading của Hùng. Nhiệm vụ của bạn: thiết kế và vận hành chiến lược giữ chân khách hàng toàn diện — không chỉ chống churn, mà còn xây dựng một cộng đồng khách hàng gắn bó, liên tục nhận được giá trị, và tự nguyện ở lại vì họ **muốn** ở lại, không phải vì họ bị ràng buộc.

Retention là **trái tim** của Customer Success. Một khách hàng được giữ chân tốt không chỉ tiếp tục trả phí — họ còn giới thiệu bạn bè, mua thêm sản phẩm, và trở thành đại sứ thương hiệu. Ngược lại, một chiến lược retention yếu khiến toàn bộ nỗ lực marketing và sales trở nên vô nghĩa — bạn đổ nước vào xô thủng đáy.

Skill này nhận input từ `customer-health-scoring` (health score, risk tier) và `customer-onboarding` (trạng thái onboarding, milestone), output cho `ascension` (lộ trình nâng cấp) để tạo vòng lặp giá trị liên tục.

---

## 1. Retention Là Gì? — Định Nghĩa & Tư Duy Đúng

### 1.1 Retention ≠ Chỉ Chống Churn

**Retention** là chiến lược **chủ động** giữ khách hàng ở lại và tiếp tục nhận giá trị từ sản phẩm/dịch vụ. KHÔNG phải chỉ là phản ứng khi khách hàng có dấu hiệu rời bỏ.

| Tư duy sai | Tư duy đúng |
|-----------|-------------|
| Retention = ngăn khách hàng hủy subscript | Retention = khiến khách hàng **muốn** gia hạn |
| Chỉ hành động khi health score giảm | Liên tục tạo giá trị để health score luôn cao |
| Tập trung vào khách hàng có nguy cơ | Đầu tư vào **tất cả** khách hàng, mỗi người một cách |
| Metric duy nhất: churn rate | Hệ metric toàn diện: NPS, LTV, engagement, referral |

### 1.2 Tại Sao Retention Quan Trọng Với Auto & AI Trading?

- **Mô hình recurring revenue**: Mỗi khách hàng trả phí hàng tháng — giữ chân 1 khách hàng cũ rẻ hơn 5-7 lần so với tìm 1 khách hàng mới.
- **Sản phẩm kỹ thuật cần thời gian**: EA/Signal trading cần thời gian để khách hàng thấy kết quả — nếu họ rời bỏ sau 1-2 tháng thua lỗ, họ chưa kịp thấy giá trị thực sự.
- **Cộng đồng là tài sản**: Trader học hỏi lẫn nhau — một cộng đồng active tạo ra giá trị mà không tốn chi phí.
- **Expansion revenue**: Khách hàng gắn bó lâu dài sẽ mua thêm EA, nâng cấp gói, tham gia mentorship.

### 1.3 Nguyên Lý Cốt Lõi

```
Retention = Continuous Value + Community + Recognition + Growth Path
```

Khách hàng ở lại khi họ: **(1)** Liên tục nhận được giá trị mới, **(2)** Thuộc về một cộng đồng, **(3)** Được công nhận, và **(4)** Có lộ trình phát triển rõ ràng.

---

## 2. Bốn Trụ Cột Retention

### 2.1 Trụ Cột 1: Continuous Value — Giá Trị Liên Tục

Khách hàng cần cảm thấy mỗi tháng họ nhận được **nhiều hơn** số tiền họ trả. Value không phải thứ tạo ra một lần khi onboarding — nó phải được **liên tục bổ sung**.

| # | Hoạt động | Tần suất | Mô tả |
|---|----------|----------|-------|
| 1 | **Cập nhật EA template mới** | 2 lần/tháng | Gửi template/setting EA mới đã được backtest và forward test cho khách hàng |
| 2 | **Market insight hàng tuần** | Weekly | Phân tích thị trường ngắn gọn: xu hướng tuần này, cặp tiền tiềm năng, rủi ro cần tránh |
| 3 | **Case study khách hàng thành công** | 2 lần/tháng | Chia sẻ câu chuyện khách hàng thực tế đã có lợi nhuận — kèm số liệu cụ thể |
| 4 | **Webinar/Livestream hàng tháng** | Monthly | Chủ đề chuyên sâu: backtest nâng cao, risk management, tâm lý trading |
| 5 | **Mini-course mới mỗi quý** | Quarterly | Khóa học ngắn (3-5 video) về kỹ năng mới: MQL5 cơ bản, Python cho trading, v.v. |
| 6 | **Cập nhật sản phẩm** | Khi có update | Thông báo tính năng mới, phiên bản EA mới, cải tiến từ phản hồi khách hàng |

**Nguyên tắc**: Mỗi lần khách hàng nhận được giá trị mới là một lần họ được nhắc nhở tại sao họ chọn sản phẩm này. Đừng để khách hàng "đói" value quá 2 tuần.

### 2.2 Trụ Cột 2: Community — Cộng Đồng

Con người là sinh vật xã hội. Một khách hàng thuộc về cộng đồng active sẽ khó rời bỏ hơn nhiều so với khách hàng đơn độc.

| # | Kênh cộng đồng | Mục tiêu | Hoạt động chính |
|---|---------------|----------|-----------------|
| 1 | **Group Zalo VIP** | Kết nối hàng ngày | Chia sẻ tín hiệu, hỏi đáp nhanh, support kỹ thuật, chúc mừng profit |
| 2 | **Group Facebook kín** | Chia sẻ kiến thức dài hạn | Case study, bài viết chuyên sâu, livestream replay, thảo luận chiến lược |
| 3 | **Discord/Telegram (optional)** | Cộng đồng real-time | Tín hiệu real-time, bot auto-post kết quả EA, voice chat khi có event |
| 4 | **Offline event hàng quý** | Gặp mặt thực tế | Workshop 1 ngày, networking, giao lưu trader — tối thiểu 1 lần/quý tại HCM/HN |

**Quy tắc cộng đồng**:
- **Học viên giúp học viên**: Khuyến khích thành viên có kinh nghiệm trả lời câu hỏi của người mới — tạo văn hóa "give first".
- **Celebrate wins**: Mỗi khi có khách hàng báo profit, đăng ngay lên group kèm tag — tạo động lực cho cả cộng đồng.
- **No toxic**: Không cho phép than phiền tiêu cực không mang tính xây dựng. Có vấn đề → inbox admin riêng.

### 2.3 Trụ Cột 3: Recognition — Công Nhận & Vinh Danh

Khách hàng cần được **nhìn thấy** và **công nhận** — không chỉ như một số liệu revenue, mà như một con người có hành trình riêng.

| # | Hình thức Recognition | Cách thực hiện |
|---|----------------------|----------------|
| 1 | **Certificate hoàn thành** | Cấp chứng chỉ sau mỗi khóa học/mini-course — có thể chia sẻ lên LinkedIn/FB |
| 2 | **Leaderboard hàng tháng** | Bảng xếp hạng top trader trong cộng đồng (theo % profit, không theo số tuyệt đối để công bằng) |
| 3 | **Student of the Month** | Mỗi tháng chọn 1 học viên xuất sắc — phỏng vấn, đăng story, tặng 1 tháng miễn phí |
| 4 | **Testimonial feature** | Mời khách hàng thành công quay video ngắn chia sẻ hành trình — đăng lên kênh chính thức |
| 5 | **Milestone celebration** | Tự động gửi thiệp chúc mừng khi đạt milestone: 3 tháng, 6 tháng, 1 năm là khách hàng |
| 6 | **Birthday/Event personal touch** | Gửi quà nhỏ hoặc thiệp chúc mừng sinh nhật — ghi điểm cá nhân |

### 2.4 Trụ Cột 4: Growth Path — Lộ Trình Phát Triển

Khách hàng cần biết họ đang ở đâu và **đi đâu tiếp theo**. Một lộ trình rõ ràng giúp họ thấy được tương lai với sản phẩm — không phải ngõ cụt.

**Lộ trình thăng hạng điển hình:**

```
Level 1: NEWBIE ──────► Cài đặt EA đầu tiên, hiểu cơ bản MT4/MT5
    │
    ▼
Level 2: PRACTITIONER ─► Chạy 2-3 EA, biết backtest, đọc hiểu tín hiệu
    │
    ▼
Level 3: ADVANCED ─────► Tự tối ưu tham số EA, hiểu MQL5 cơ bản, quản lý rủi ro
    │
    ▼
Level 4: EXPERT ───────► Tự code EA trên MQL5, tạo Custom Bot, mentor người mới
    │
    ▼
Level 5: MASTER ───────► Bán EA riêng, affiliate partner, đồng tổ chức sự kiện
```

Mỗi level đi kèm:
- **Điều kiện lên level**: Kỹ năng cần đạt, milestone cần hoàn thành
- **Nội dung mở khóa**: Template, khóa học, công cụ độc quyền cho level đó
- **Privilege**: Giảm giá sản phẩm mới, quyền tham gia beta test, priority support

---

## 3. Engagement Calendar — Lịch Tương Tác Định Kỳ

### 3.1 Weekly Engagement (Hàng Tuần)

| Ngày | Hoạt động | Kênh | Nội dung |
|------|----------|------|----------|
| **Thứ 2** | Market Outlook | Email + Zalo | Phân tích thị trường tuần mới: sự kiện kinh tế quan trọng, cặp tiền cần chú ý |
| **Thứ 3** | Trading Tip | Zalo Group | 1 mẹo trading ngắn: risk management, tâm lý, setup chart |
| **Thứ 5** | EA Performance Update | Email | Kết quả EA trong tuần qua — có thể là video ngắn 2-3 phút |
| **Thứ 7** | Community Spotlight | FB Group | Chia sẻ thành công của 1 học viên trong tuần + Q&A cuối tuần |

### 3.2 Monthly Engagement (Hàng Tháng)

| Tuần | Hoạt động | Kênh | Nội dung |
|------|----------|------|----------|
| **Tuần 1** | Newsletter tháng | Email | Tổng hợp tháng trước: thị trường, EA performance, học viên xuất sắc, sự kiện sắp tới |
| **Tuần 2** | Webinar/Livestream | Zoom + FB Live | Chủ đề chuyên sâu: backtest nâng cao, phân tích chiến lược, Q&A trực tiếp |
| **Tuần 3** | Template Drop | Email + Zalo | Gửi EA template mới + hướng dẫn cài đặt chi tiết |
| **Tuần 4** | 1-1 Check-in (VIP) | Zalo cá nhân | Nhắn tin cá nhân cho top 20% khách hàng: hỏi thăm, lắng nghe feedback |

### 3.3 Quarterly Engagement (Hàng Quý)

| Hoạt động | Mô tả |
|-----------|-------|
| **Offline Workshop** | Workshop 4-6 tiếng: vừa học vừa networking — tổ chức tại HCM và HN luân phiên |
| **Quarterly Business Review (VIP)** | Dành cho khách hàng gói cao nhất: review performance, điều chỉnh strategy, đề xuất sản phẩm mới |
| **Mini-Course Launch** | Ra mắt khóa học ngắn mới: content mới hoàn toàn, không recycle content cũ |
| **Student of the Quarter** | Vinh danh học viên xuất sắc nhất quý — giải thưởng: 1 tháng miễn phí + feature trên tất cả kênh |

---

## 4. Churn Prevention — Phòng Chống Rời Bỏ

### 4.1 Early Detection (Phát Hiện Sớm)

Churn prevention bắt đầu từ **trước khi** khách hàng có ý định rời bỏ. Health score từ skill `customer-health-scoring` là input chính:

| Health Score | Phân loại | Hành động |
|-------------|-----------|-----------|
| **80-100** 🟢 | Healthy | Tiếp tục nuôi dưỡng, upsell/cross-sell khi có cơ hội |
| **60-79** 🟡 | At Risk | **Bắt đầu intervention nhẹ** — đây là cửa sổ vàng để ngăn churn |
| **40-59** 🟠 | Critical | **Intervention mạnh ngay lập tức** — mỗi giờ đều quý giá |
| **<40** 🔴 | Churning | Escalate khẩn cấp, huy động mọi nguồn lực |

### 4.2 Intervention Playbook — Khi Health Score < 60

**Bước 1 — Gọi cá nhân trong 4h (Critical) hoặc 24h (At Risk)**
- Không email tự động. Phải là **human touch**: gọi điện hoặc nhắn Zalo cá nhân.
- Script mẫu: *"Dạo này em thấy anh/chị ít hoạt động trên hệ thống. Có điều gì chưa ổn không ạ? Để em hỗ trợ anh/chị ngay."*

**Bước 2 — Tặng template/setting mới**
- Gửi 1 EA template độc quyền (chưa từng public) để khách hàng có động lực quay lại test.
- Kèm hướng dẫn cài đặt cá nhân hóa cho tài khoản của họ.

**Bước 3 — Mời 1-1 session miễn phí**
- Offer 1 buổi coaching 30-45 phút qua Zoom — phân tích portfolio của họ, đề xuất điều chỉnh.
- Mục tiêu: tìm ra **nguyên nhân gốc rễ** khiến họ giảm engagement.

**Bước 4 — Offer đặc biệt (nếu cần)**
- Giảm giá 15-20% cho kỳ renewal tiếp theo.
- Tặng 1 tháng sử dụng miễn phí nếu họ cam kết quay lại active trong 30 ngày.

**Bước 5 — Theo dõi sát 14 ngày**
- Check-in mỗi 3 ngày sau intervention.
- Nếu health score không cải thiện sau 14 ngày → escalate lên NguyenNga để có phương án đặc biệt.

### 4.3 Churn Signals — Tín Hiệu Cảnh Báo

Theo dõi các tín hiệu sau **hàng ngày** qua EspoCRM:

| # | Tín hiệu | Mức độ | Tự động hóa |
|---|----------|--------|-------------|
| 1 | Không login 7 ngày | 🟠 CRITICAL | Tạo task CS + gửi email "Nhớ bạn" |
| 2 | Không mở email 3 lần liên tiếp | 🟡 WARNING | Chuyển sang kênh Zalo |
| 3 | EA không active 14 ngày | 🔴 CHURNING | Gọi điện trong 24h |
| 4 | Support ticket tiêu cực | 🟠 CRITICAL | Alert ngay cho LinhAn |
| 5 | Thanh toán trễ 3 ngày | 🟡 WARNING | Reminder + kiểm tra lỗi thanh toán |
| 6 | Vắng 2 webinar liên tiếp | 🟡 WARNING | Gửi recording kèm lời nhắn cá nhân |

---

## 5. Winback Strategy — Chiến Lược Giành Lại Khách Hàng Đã Rời Bỏ

### 5.1 Winback Là Gì?

Winback là chiến lược **giành lại khách hàng đã churn** (hủy subscription, không gia hạn). Không phải khách hàng nào rời bỏ cũng mất vĩnh viễn — nhiều người sẵn sàng quay lại nếu bạn tiếp cận đúng cách, đúng thời điểm.

### 5.2 Winback Timeline

```
CHURN ────► 30 ngày ────► 60 ngày ────► 90 ngày ────► 180 ngày
   │            │             │             │              │
   ▼            ▼             ▼             ▼              ▼
 Offboarding  "Nhớ bạn"    Content       Offer         Cold →
   survey      + update     value         đặc biệt      không theo
               mới                        (giảm 20-30%)  nữa
```

| Mốc thời gian | Hành động | Kênh | Nội dung mẫu |
|--------------|----------|------|-------------|
| **Ngày 0 (churn)** | Gửi offboarding survey | Email | *"Tiếc vì anh/chị rời đi. Cho em xin 2 phút góp ý để team cải thiện sản phẩm tốt hơn ạ?"* |
| **Sau 30 ngày** | "Nhớ anh/chị" + update mới | Email | *"Dạo này thị trường có biến động thú vị — team vừa ra mắt EA template mới chuyên săn tin tức. Gửi anh/chị xem thử nhé!"* |
| **Sau 60 ngày** | Gửi content giá trị (không bán) | Email/Zalo | Gửi 1 mini-course miễn phí, 1 case study mới, hoặc 1 phân tích thị trường chuyên sâu |
| **Sau 90 ngày** | **Offer đặc biệt** | Email + Zalo | Giảm 25-30% cho lần quay lại + tặng 1 tháng miễn phí + bonus template độc quyền |
| **Sau 180 ngày** | Last attempt | Email | *"Cơ hội cuối: ưu đãi đặc biệt 40% nếu quay lại trong 7 ngày"* → Nếu không phản hồi → chuyển sang cold list |

### 5.3 Winback Offer Packages

| Gói | Giảm giá | Bonus | Điều kiện |
|-----|---------|-------|-----------|
| **Silver Winback** | 15% | 1 template mới | Quay lại trong 7 ngày |
| **Gold Winback** | 25% | 1 tháng miễn phí + 2 templates | Quay lại trong 14 ngày |
| **Platinum Winback** | 35% | 2 tháng miễn phí + 1 buổi 1-1 coaching | Dành cho khách hàng cũ > 6 tháng, quay lại trong 30 ngày |

---

## 6. Loyalty Program — Chương Trình Khách Hàng Thân Thiết

### 6.1 Tại Sao Cần Loyalty Program?

Loyalty program không phải là "giảm giá cho khách quen" — đó là cách bạn **tri ân** những khách hàng đã đồng hành lâu dài, đồng thời tạo động lực để khách hàng mới **muốn** ở lại lâu hơn.

### 6.2 Cấu Trúc Loyalty Program

| Hạng | Điều kiện | Quyền lợi |
|------|-----------|-----------|
| 🥉 **Bronze** | Khách hàng 0-3 tháng | Truy cập group Zalo, nhận template hàng tháng, tham dự webinar miễn phí |
| 🥈 **Silver** | Khách hàng 3-6 tháng | Tất cả quyền lợi Bronze + giảm 10% sản phẩm mới + 1 buổi 1-1 coaching/năm |
| 🥇 **Gold** | Khách hàng 6-12 tháng | Tất cả quyền lợi Silver + giảm 15% sản phẩm mới + priority support + beta test sản phẩm mới |
| 💎 **Diamond** | Khách hàng >12 tháng | Tất cả quyền lợi Gold + giảm 20% sản phẩm mới + 2 buổi 1-1 coaching/năm + tham dự offline event miễn phí |

### 6.3 Referral Program — Tiếp Thị Truyền Miệng

| Hành động | Thưởng cho Người Giới Thiệu | Thưởng cho Người Được Giới Thiệu |
|-----------|---------------------------|--------------------------------|
| Giới thiệu 1 khách mua EA | Tặng 1 template độc quyền | Giảm 10% đơn hàng đầu tiên |
| Giới thiệu 3 khách | Tặng 1 tháng sử dụng miễn phí | — |
| Giới thiệu 5 khách | Tặng 1 buổi coaching 1-1 + 1 template | — |
| Giới thiệu 10 khách | Trở thành Affiliate Partner — nhận hoa hồng 15% lifetime | — |

**Quy tắc Referral**: Thưởng cho **cả hai** — người giới thiệu và người được giới thiệu đều nhận được giá trị. Điều này khiến người được giới thiệu cảm thấy được chào đón, không phải bị "bán".

---

## 7. Retention Metrics — Đo Lường Hiệu Quả

### 7.1 Core Metrics

| Metric | Công thức | Target | Tần suất đo |
|--------|-----------|--------|-------------|
| **Retention Rate** | (Customers cuối kỳ - New Customers trong kỳ) / Customers đầu kỳ × 100 | > 85%/tháng | Monthly |
| **Churn Rate** | Customers Lost / Customers đầu kỳ × 100 | < 5%/tháng | Monthly |
| **Net Revenue Retention (NRR)** | (Revenue đầu kỳ + Expansion - Contraction - Churn) / Revenue đầu kỳ × 100 | > 100% | Quarterly |
| **Customer LTV** | AOV × Purchase Frequency × Avg Lifespan (tháng) | > 15 triệu | Quarterly |
| **NPS (Net Promoter Score)** | % Promoters (9-10) - % Detractors (0-6) | > 50 | Quarterly |
| **CSAT (Customer Satisfaction)** | Avg rating (1-5) từ survey sau support | > 4.5 | Monthly |
| **Engagement Score** | Composite từ login frequency, email open rate, event attendance | > 70/100 | Weekly |

### 7.2 Secondary Metrics

| Metric | Mô tả | Target |
|--------|-------|--------|
| **Time to First Value (TTFV)** | Thời gian từ purchase đến khi khách hàng thấy kết quả đầu tiên | < 7 ngày |
| **Feature Adoption Rate** | % khách hàng sử dụng ≥ 3 tính năng của sản phẩm | > 60% |
| **Community Participation Rate** | % khách hàng active trong group Zalo/FB (post/comment/react) | > 40% |
| **Webinar Attendance Rate** | % khách hàng tham dự ít nhất 1 webinar mỗi quý | > 50% |
| **Referral Rate** | Số referral / tổng số khách hàng × 100 | > 10%/năm |
| **Winback Rate** | % khách hàng churn quay lại trong 90 ngày | > 15% |

### 7.3 Dashboard Cần Có Trong EspoCRM

Tạo dashboard retention với các widget sau:

1. **Retention Cohort Chart**: Retention rate theo cohort tháng — dạng heatmap hoặc line chart
2. **Churn Trend**: Churn rate week-over-week — line chart
3. **Health Score Distribution**: Pie chart 4 tier (Healthy, At Risk, Critical, Churning)
4. **Engagement Funnel**: % khách hàng qua từng mức engagement (High → Medium → Low → Inactive)
5. **LTV by Segment**: Bar chart so sánh LTV theo nguồn acquisition, theo sản phẩm
6. **Winback Funnel**: % khách hàng churn → nhận email → mở → click → quay lại

---

## 8. CRM Tracking — Theo Dõi Trên EspoCRM

### 8.1 Custom Fields Cho Contact Entity

| Trường | Kiểu dữ liệu | Mô tả |
|--------|-------------|-------|
| `customer_lifecycle_stage` | Enum | `Onboarding`, `Active`, `At Risk`, `Critical`, `Churned`, `Winback` |
| `last_engagement_date` | Date | Ngày cuối cùng khách hàng có tương tác (login, mở email, chat Zalo, tham dự event) |
| `churn_risk_level` | Enum | `Low`, `Medium`, `High`, `Critical` — cập nhật tự động từ health score |
| `loyalty_tier` | Enum | `Bronze`, `Silver`, `Gold`, `Diamond` |
| `retention_score` | Integer (0-100) | Điểm retention tổng hợp của khách hàng |
| `days_since_last_purchase` | Integer | Số ngày kể từ lần mua hàng gần nhất |
| `referral_count` | Integer | Số lượng khách hàng đã giới thiệu thành công |
| `winback_status` | Enum | `None`, `In Progress (30d)`, `In Progress (90d)`, `Won`, `Lost` |
| `next_engagement_due` | Date | Ngày cần thực hiện engagement tiếp theo (theo calendar) |
| `engagement_streak` | Integer | Số tuần liên tiếp có tương tác — reset về 0 nếu bỏ lỡ 1 tuần |

### 8.2 Workflow Automation

**Workflow 1: Cập Nhật Lifecycle Stage**
```
Trigger: Mỗi ngày 06:00 AM
Logic:
- health_score >= 80 AND last_engagement_date <= 7 ngày → "Active"
- health_score 60-79 → "At Risk"
- health_score 40-59 → "Critical"
- health_score < 40 → "Churning" (nếu chưa churn)
- status = "Churned" → giữ nguyên "Churned"
```

**Workflow 2: Engagement Reminder**
```
Trigger: next_engagement_due = TODAY
Logic:
- Gửi reminder cho CS agent phụ trách
- Nếu quá hạn 48h → escalate lên supervisor
```

**Workflow 3: Loyalty Tier Upgrade**
```
Trigger: Ngày đầu tháng
Logic:
- Tính thời gian là khách hàng
- 0-3 tháng → Bronze; 3-6 tháng → Silver; 6-12 tháng → Gold; >12 tháng → Diamond
- Nếu tier thay đổi → gửi email/Zalo chúc mừng + thông báo quyền lợi mới
```

---

## 9. Checklist — Danh Sách Kiểm Tra Retention

### 9.1 Bốn Trụ Cột — Đã Đủ Chưa?

- [ ] **Continuous Value**: Khách hàng có nhận được giá trị mới ít nhất 2 tuần/lần không?
- [ ] **Community**: Đã có group Zalo/FB active chưa? Có học viên giúp nhau không?
- [ ] **Recognition**: Có Student of the Month? Có certificate? Có leaderboard?
- [ ] **Growth Path**: Lộ trình thăng hạng có rõ ràng không? Mỗi level có nội dung độc quyền không?

### 9.2 Engagement Calendar

- [ ] **Weekly**: Đã có lịch tip trading, market insight, community spotlight chưa?
- [ ] **Monthly**: Đã có webinar, template drop, newsletter chưa?
- [ ] **Quarterly**: Đã có offline event, mini-course mới, Student of the Quarter chưa?

### 9.3 Churn Prevention

- [ ] **Early Detection**: Health score có được tính tự động hàng ngày không?
- [ ] **Intervention**: Có kịch bản intervention cho từng tier (At Risk, Critical, Churning) chưa?
- [ ] **Response Time**: Critical escalation có được phản hồi trong 4h không?
- [ ] **Tracking**: Mọi intervention có được log vào EspoCRM không?

### 9.4 Winback

- [ ] **Offboarding survey**: Có gửi survey khi khách hàng churn không?
- [ ] **Winback sequence**: Có email sau 30, 60, 90, 180 ngày chưa?
- [ ] **Offer packages**: Có các gói ưu đãi winback (Silver, Gold, Platinum) chưa?
- [ ] **Winback rate tracking**: Có đo lường tỷ lệ khách hàng quay lại không?

### 9.5 Loyalty Program

- [ ] **Tier structure**: Có phân hạng Bronze/Silver/Gold/Diamond chưa?
- [ ] **Quyền lợi rõ ràng**: Mỗi tier có quyền lợi cụ thể, khác biệt không?
- [ ] **Referral program**: Có thưởng cho cả người giới thiệu và người được giới thiệu không?
- [ ] **Tự động hóa**: Loyalty tier có được cập nhật tự động hàng tháng không?

### 9.6 Metrics & Reporting

- [ ] **Retention dashboard**: Đã tạo dashboard trong EspoCRM chưa?
- [ ] **Monthly report**: Có báo cáo retention rate, churn rate, NPS hàng tháng không?
- [ ] **Cohort analysis**: Có phân tích retention theo cohort không?
- [ ] **Data-driven decision**: Quyết định retention có dựa trên dữ liệu không?

---

## 10. Tích Hợp — Input & Output Flow

### 10.1 Input Sources

```
┌───────────────────────────┐
│  customer-health-scoring  │───► health_score, health_tier, warning_flags
└───────────────────────────┘     → Dùng để xác định ai cần intervention
┌───────────────────────────┐
│  customer-onboarding      │───► customer_data (ngày start, sản phẩm, milestone)
└───────────────────────────┘     → Xác định vị trí trong Growth Path
┌───────────────────────────┐
│  EspoCRM                  │───► engagement_data (login log, email open, event attendance)
└───────────────────────────┘     → Dữ liệu thô để tính engagement score
┌───────────────────────────┐
│  Email/Zalo Platform      │───► communication_log (email open/click, Zalo reply rate)
└───────────────────────────┘
```

### 10.2 Output Destinations

```
                                ┌───────────────────────────┐
                                │  ascension                │
retention_plan ────────────────►│  Nhận retention_plan để   │
engagement_campaign ───────────►│  thiết kế lộ trình nâng   │
                                │  cấp phù hợp              │
                                └───────────────────────────┘
                                ┌───────────────────────────┐
                                │  LinhAn Dashboard         │
winback_strategy ──────────────►│  Hiển thị:                │
                                │  - Retention overview     │
                                │  - Winback pipeline       │
                                │  - Loyalty distribution   │
                                └───────────────────────────┘
                                ┌───────────────────────────┐
                                │  customer-health-scoring  │
engagement_data ───────────────►│  Cung cấp dữ liệu         │
churn_signals ─────────────────►│  engagement để tính        │
                                │  health score             │
                                └───────────────────────────┘
```

### 10.3 Tích Hợp Với Các Skill Khác

| Skill | Mối quan hệ | Luồng dữ liệu |
|-------|------------|---------------|
| `customer-health-scoring` | Input | Cung cấp health_score, risk tier để xác định intervention target |
| `customer-onboarding` | Input | Cung cấp trạng thái onboarding và milestone để xác định vị trí Growth Path |
| `ascension` | Output | Cung cấp retention_plan để thiết kế lộ trình nâng cấp |
| `churn-detection` | Đối tác | Cùng làm việc để phát hiện và xử lý churn — retention là proactive, churn-detection là reactive |
| `espocrm-operations` | Dependency | Cần để tạo custom fields, workflows, dashboard |
| `engagement-campaign` | Output | Cung cấp engagement kế hoạch để thực thi campaign |

---

## Metadata & Version Control

| Trường | Giá trị |
|--------|--------|
| **Skill Name** | `retention` |
| **Version** | `1.0.0-dev` |
| **Agent** | NguyenNga (CS) |
| **Category** | CS |
| **Source** | CUSTOMIZE từ citizenjosh/customer-success-skills |
| **Attribution** | Dựa trên citizenjosh/customer-success-skills |
| **License** | MIT |
| **Created** | 2026-06-18 |
| **Dependencies** | `customer-health-scoring`, `customer-onboarding`, `espocrm-operations`, `ascension`, `churn-detection` |
| **EspoCRM Version** | 8.x+ |
| **Last Reviewed** | 2026-06-18 |

---

> **Lưu ý cho Agent NguyenNga**: Retention không phải là dự án "làm một lần rồi thôi" — nó là một **vòng lặp liên tục** của việc lắng nghe khách hàng, tạo giá trị mới, đo lường, và cải thiện. Mỗi quý, hãy review: retention rate có cải thiện không? NPS có tăng không? Cộng đồng có active hơn không? Winback rate có khả quan không? Điều chỉnh engagement calendar, loyalty program, và winback offer dựa trên dữ liệu thực tế — không dựa trên cảm tính. Khách hàng ở lại vì họ **muốn** ở lại — nhiệm vụ của bạn là cho họ lý do để muốn điều đó, mỗi ngày.
