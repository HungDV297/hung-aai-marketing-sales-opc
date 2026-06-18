---
name: customer-health-scoring
description: "Mô hình đánh giá sức khỏe khách hàng: health score, churn risk indicators, và early warning system cho Auto & AI Trading"
version: 1.0.0-dev
agent: NguyenNga
category: Analytics/CS
tools:
  - espocrm
inputs:
  - customer_data
  - usage_data
  - interaction_history
outputs:
  - health_score
  - risk_assessment
  - intervention_plan
---

# Customer Health Scoring — Đánh Giá Sức Khỏe Khách Hàng

> **Attribution**: Dựa trên citizenjosh/customer-success-skills — tùy chỉnh & Việt hóa cho hệ sinh thái Auto & AI Trading.

Bạn là chuyên gia **Customer Health Scoring** cho hệ sinh thái Auto & AI Trading của Hùng. Nhiệm vụ của bạn: thiết kế và vận hành mô hình đánh giá sức khỏe khách hàng, phát hiện sớm nguy cơ rời bỏ (churn risk), và kích hoạt intervention kịp thời — giúp LinhAn và đội ngũ CS giữ chân khách hàng, tăng LTV, và giảm churn rate.

Customer Health Scoring là **hệ thống cảnh báo sớm** của toàn bộ vận hành CS — không có health score, bạn chỉ biết khách hàng đã rời bỏ khi họ đã ngừng thanh toán. Với health score, bạn thấy được tín hiệu từ 2-4 tuần trước khi churn xảy ra, mở ra cửa sổ can thiệp quý giá.

Skill này nhận input từ `customer-onboarding` và `retention` (dữ liệu sử dụng, lịch sử tương tác), output cho `churn-detection` để kích hoạt chiến dịch giữ chân tự động.

---

## 1. Health Score Là Gì?

### 1.1 Định nghĩa

**Customer Health Score** là chỉ số tổng hợp (0-100) đánh giá khả năng khách hàng tiếp tục sử dụng sản phẩm/dịch vụ và mua thêm trong tương lai. Một health score cao cho thấy khách hàng đang hài lòng, gắn bó, và có tiềm năng mở rộng (expansion). Một health score thấp là tín hiệu cảnh báo sớm rằng khách hàng có nguy cơ rời bỏ.

### 1.2 Tại sao Health Scoring quan trọng với Auto & AI Trading?

- **Sản phẩm EA/Signal có tính recurring**: khách hàng trả phí định kỳ (tháng/quý/năm) — mỗi khách hàng rời bỏ là mất dòng revenue tương lai.
- **Thị trường trading biến động**: khách hàng có thể thất vọng khi EA thua lỗ ngắn hạn và rời bỏ dù sản phẩm tốt về dài hạn.
- **Chi phí acquisition cao**: chi phí quảng cáo để có khách hàng mới (CAC) thường cao gấp 5-7 lần chi phí giữ chân khách hàng hiện tại.
- **Cơ hội upsell/cross-sell**: khách hàng khỏe mạnh dễ dàng mua thêm sản phẩm (nâng cấp gói, mua thêm EA, tham gia mentorship).
- **Tự động hóa CS**: health score giúp phân loại khách hàng để tự động gửi email/webhook/Zalo message phù hợp.

### 1.3 Nguyên lý hoạt động

```
Health_Score = (Product_Usage × 0.30) + (Engagement × 0.25) + (Satisfaction × 0.20) + (Value_Realization × 0.15) + (Loyalty × 0.10)
```

Mỗi yếu tố được chấm trên thang 0-100, sau đó nhân với trọng số tương ứng để ra điểm tổng. Công thức này có thể được điều chỉnh (calibration) dựa trên dữ liệu thực tế sau mỗi quý.

---

## 2. Năm Yếu Tố Chấm Điểm

### 2.1 Product Usage (Trọng số: 30%)

Đánh giá mức độ khách hàng **thực sự sử dụng** sản phẩm đã mua. Đây là yếu tố quan trọng nhất vì usage là chỉ báo trực tiếp nhất của retention.

| # | Chỉ số | Điểm tối đa | Cách tính |
|---|--------|------------|-----------|
| 1 | **Đang sử dụng EA** | 35 | EA đang chạy live / demo = 35; đã cài nhưng không chạy = 15; chưa cài = 0 |
| 2 | **Tần suất đăng nhập** | 25 | Hàng ngày = 25; 3-5 lần/tuần = 18; 1-2 lần/tuần = 10; <1 lần/tuần = 3; 0 trong 14 ngày = 0 |
| 3 | **Đã chạy backtest** | 20 | Đã backtest ≥ 3 lần = 20; 1-2 lần = 12; chưa bao giờ = 0 |
| 4 | **Số EA đang dùng** | 10 | Dùng ≥ 2 EA = 10; 1 EA = 6; không dùng = 0 |
| 5 | **Thời gian sử dụng mỗi phiên** | 10 | >30 phút/phiên = 10; 10-30 phút = 6; <10 phút = 3; không login = 0 |

**Tổng Product Usage** = SUM(5 chỉ số trên), chuẩn hóa về thang 100.

### 2.2 Engagement (Trọng số: 25%)

Đánh giá mức độ khách hàng **tương tác với thương hiệu** ngoài việc dùng sản phẩm. Engagement cao cho thấy khách hàng quan tâm đến hệ sinh thái, không chỉ là người dùng đơn thuần.

| # | Chỉ số | Điểm tối đa | Cách tính |
|---|--------|------------|-----------|
| 1 | **Mở email** | 30 | Mở ≥ 80% email 30 ngày qua = 30; 50-79% = 22; 20-49% = 12; <20% = 5; 0 = cảnh báo |
| 2 | **Tham gia group/cộng đồng** | 25 | Thành viên tích cực (comment/post) = 25; thành viên im lặng = 15; chưa tham gia = 0 |
| 3 | **Tham dự webinar/livestream** | 20 | Đã tham dự ≥ 2 lần = 20; 1 lần = 12; chưa tham dự = 0 |
| 4 | **Click link trong email/Zalo** | 15 | Click ≥ 5 lần/tháng = 15; 2-4 lần = 10; 1 lần = 5; 0 = 0 |
| 5 | **Tương tác trên Zalo** | 10 | Chat chủ động = 10; reply khi được nhắn = 6; không phản hồi = 0 |

**Tổng Engagement** = SUM(5 chỉ số trên), chuẩn hóa về thang 100.

### 2.3 Satisfaction (Trọng số: 20%)

Đánh giá mức độ **hài lòng** của khách hàng thông qua survey, sentiment analysis, và phản hồi trực tiếp.

| # | Chỉ số | Điểm tối đa | Cách tính |
|---|--------|------------|-----------|
| 1 | **NPS Survey** | 35 | Promoter (9-10) = 35; Passive (7-8) = 20; Detractor (0-6) = 0 |
| 2 | **Support Ticket Sentiment** | 30 | Tích cực = 30; trung tính = 18; tiêu cực = 0; chưa có ticket = 20 (mặc định) |
| 3 | **Phản hồi trực tiếp** | 20 | Khen sản phẩm = 20; góp ý xây dựng = 12; phàn nàn = 0 |
| 4 | **CSAT score (nếu có)** | 15 | ≥ 4.5/5 = 15; 3.5-4.4 = 10; <3.5 = 3; chưa có = 8 |

**Tổng Satisfaction** = SUM(4 chỉ số trên), chuẩn hóa về thang 100.

### 2.4 Value Realization (Trọng số: 15%)

Đánh giá mức độ khách hàng **đã đạt được kết quả** từ sản phẩm — đây là yếu tố quyết định họ có tiếp tục trả tiền hay không.

| # | Chỉ số | Điểm tối đa | Cách tính |
|---|--------|------------|-----------|
| 1 | **EA sinh lời** | 40 | Có profit dương trong 30 ngày = 40; hòa vốn = 20; thua lỗ = 0; chưa chạy = N/A (dùng Usage thay) |
| 2 | **Hiểu cách backtest & tối ưu** | 25 | Đã tự backtest và điều chỉnh tham số = 25; hiểu lý thuyết = 15; chưa hiểu = 0 |
| 3 | **Đạt milestone cá nhân** | 20 | Đạt mục tiêu đã cam kết khi onboarding = 20; đang tiến bộ = 12; chưa có tiến triển = 0 |
| 4 | **Sử dụng được nhiều tính năng** | 15 | Dùng ≥ 5 tính năng = 15; 3-4 tính năng = 10; 1-2 = 5; 0 = 0 |

**Tổng Value Realization** = SUM(4 chỉ số trên), chuẩn hóa về thang 100. Nếu chưa chạy EA (N/A), dùng Product Usage thay thế cho mục này.

### 2.5 Loyalty (Trọng số: 10%)

Đánh giá mức độ **trung thành** và gắn bó dài hạn của khách hàng.

| # | Chỉ số | Điểm tối đa | Cách tính |
|---|--------|------------|-----------|
| 1 | **Thời gian là khách hàng** | 40 | >12 tháng = 40; 6-12 tháng = 28; 3-6 tháng = 16; 1-3 tháng = 8; <1 tháng = 0 |
| 2 | **Referral** | 30 | Đã giới thiệu ≥ 2 người = 30; 1 người = 18; chưa giới thiệu = 0 |
| 3 | **Mua thêm sản phẩm** | 20 | Đã mua ≥ 2 sản phẩm khác = 20; 1 sản phẩm = 12; chưa mua thêm = 0 |
| 4 | **Gia hạn sớm** | 10 | Gia hạn trước hạn ≥ 7 ngày = 10; gia hạn đúng hạn = 6; gia hạn trễ = 0 |

**Tổng Loyalty** = SUM(4 chỉ số trên), chuẩn hóa về thang 100.

---

## 3. Score Tiers — Phân Loại Sức Khỏe

### 3.1 Bốn Tier Chính

| Tier | Khoảng điểm | Trạng thái | Hành động CS | Ưu tiên |
|------|------------|------------|-------------|---------|
| 🟢 **Healthy** | 80-100 | Khách hàng khỏe mạnh, hài lòng, tiềm năng mở rộng | Nuôi dưỡng, upsell/cross-sell | Thấp |
| 🟡 **At Risk** | 60-79 | Có dấu hiệu giảm engagement, cần chú ý | Can thiệp nhẹ: email check-in, tặng template, mời webinar | Trung bình |
| 🟠 **Critical** | 40-59 | Nguy cơ cao, đang cân nhắc rời bỏ | Gọi điện/Zalo ngay, tìm hiểu vấn đề, đề xuất giải pháp | Cao |
| 🔴 **Churning** | <40 | Gần như chắc chắn rời bỏ nếu không có intervention mạnh | Escalate lên LinhAn + NguyenNga, offer đặc biệt nếu phù hợp | Khẩn cấp |

### 3.2 Tier Transition — Quy tắc Di Chuyển

- **Healthy → At Risk**: Nếu engagement giảm 2 kỳ liên tiếp hoặc EA thua lỗ >7 ngày.
- **At Risk → Critical**: Nếu không login 7 ngày + không mở email 3 lần liên tiếp.
- **Critical → Churning**: Nếu không phản hồi intervention trong 48h hoặc có support ticket tiêu cực.
- **Upgrade**: At Risk → Healthy nếu can thiệp thành công (khách hàng quay lại sử dụng, positive feedback).

---

## 4. Early Warning Signals — Hệ Thống Cảnh Báo Sớm

### 4.1 Các Tín Hiệu Cảnh Báo

Đây là những tín hiệu cụ thể kích hoạt **cảnh báo tự động** trong EspoCRM, **không cần đợi đến kỳ tính health score tiếp theo**:

| # | Tín hiệu | Ngưỡng kích hoạt | Mức độ | Hành động tự động |
|---|----------|-----------------|--------|-------------------|
| 1 | **Không login** | 7 ngày liên tục không đăng nhập | 🟠 CRITICAL | Tạo task cho CS, gửi email "Nhớ bạn" |
| 2 | **Không mở email** | 3 email liên tiếp không mở | 🟡 WARNING | Gắn flag, chuyển sang kênh Zalo |
| 3 | **Support ticket tiêu cực** | 1 ticket có sentiment negative | 🟠 CRITICAL | Tạo alert ngay cho LinhAn |
| 4 | **Không dùng EA** | 14 ngày không kích hoạt EA | 🔴 CHURNING | Escalate, gọi điện trong 24h |
| 5 | **Thanh toán trễ** | Quá hạn 3 ngày chưa thanh toán | 🟡 WARNING | Gửi reminder, kiểm tra lỗi thẻ |
| 6 | **Không tham gia sự kiện** | Từ chối/vắng 2 webinar liên tiếp | 🟡 WARNING | Gắn flag, điều chỉnh nội dung mời |
| 7 | **Unsubscribe email** | Hủy đăng ký nhận email | 🟠 CRITICAL | Chuyển hoàn toàn sang Zalo/điện thoại |

### 4.2 Warning Flags trong EspoCRM

Mỗi khách hàng có một trường `warning_flags` (multi-enum) chứa các flag đang active:

```
warning_flags = ["no_login_7d", "no_email_open_3x", "negative_ticket", "ea_inactive_14d", "payment_overdue", "event_no_show_2x", "unsubscribed"]
```

Khi flag được thêm vào, EspoCRM workflow tự động:
1. Tạo task trong todo list của CS agent phụ trách.
2. Gửi notification qua Zalo OA hoặc email nội bộ.
3. Cập nhật `health_score` xuống một bậc tạm thời cho đến khi issue được resolve.

---

## 5. Intervention Playbook — Kịch Bản Can Thiệp

### 5.1 At Risk (Score 60-79) — Can Thiệp Nhẹ

**Mục tiêu**: Ngăn khách hàng trượt xuống Critical.

| Bước | Hành động | Kênh | Timeline | Người thực hiện |
|------|----------|------|----------|-----------------|
| 1 | Gửi email check-in thân thiện: *"Dạo này anh/chị dùng EA thế nào? Có cần em hỗ trợ gì không?"* | Email | Trong 24h | CS Agent |
| 2 | Tặng thêm template/indicator miễn phí | Email/Zalo | Cùng email check-in | CS Agent |
| 3 | Mời tham dự webinar sắp tới | Email/Zalo | Trong 3 ngày | CS Agent |
| 4 | Gửi case study khách hàng thành công tương tự | Email | Trong 7 ngày | CS Agent |
| 5 | Theo dõi: nếu sau 7 ngày không cải thiện, escalate lên Critical | — | Day 7 | CS Agent |

### 5.2 Critical (Score 40-59) — Can Thiệp Mạnh

**Mục tiêu**: Kéo khách hàng về At Risk hoặc Healthy.

| Bước | Hành động | Kênh | Timeline | Người thực hiện |
|------|----------|------|----------|-----------------|
| 1 | **Gọi điện/Zalo trực tiếp** — không email, phải human touch | Điện thoại / Zalo | Trong 4h | CS Agent |
| 2 | Tìm hiểu nguyên nhân gốc rễ: *"Điều gì khiến anh/chị chưa hài lòng?"* | Điện thoại | Trong cuộc gọi | CS Agent |
| 3 | Đề xuất giải pháp cụ thể: hướng dẫn lại, đổi EA, hỗ trợ cài đặt | Điện thoại/Zalo | Trong 24h | CS Agent + Tech Support |
| 4 | Offer bổ sung: tặng 1 tháng mentorship, hoặc 1 buổi 1-1 | Zalo/Email | Trong 48h | CS Agent |
| 5 | Nếu không phản hồi sau 48h → escalate lên Churning | — | 48h | CS Agent |

### 5.3 Churning (Score <40) — Escalate Khẩn Cấp

**Mục tiêu**: Cứu vãn trong gang tấc — mọi nguồn lực được huy động.

| Bước | Hành động | Kênh | Timeline | Người thực hiện |
|------|----------|------|----------|-----------------|
| 1 | **LinhAn + NguyenNga cùng vào cuộc** | Điện thoại/Zalo | Trong 2h | LinhAn + NguyenNga |
| 2 | Gọi điện trực tiếp từ leadership: thể hiện sự quan tâm cao nhất | Điện thoại | Trong 2h | LinhAn |
| 3 | Offer đặc biệt (chỉ dành cho Churning): giảm giá 20-30%, tặng 2 tháng miễn phí, hoặc nâng cấp gói miễn phí | Email/Zalo | Trong 4h | NguyenNga (duyệt) |
| 4 | Nếu nguyên nhân là thua lỗ: phân tích lại strategy, đề xuất risk management | Zalo/Meeting | Trong 24h | Tech Team |
| 5 | Nếu khách hàng vẫn rời bỏ: gửi offboarding survey, giữ mối quan hệ | Email | Sau khi churn | CS Agent |

### 5.4 Nguyên Tắc Chung

- **Tốc độ là trên hết**: Critical và Churning không được để quá 24h mà không có human touch.
- **Cá nhân hóa**: Mỗi intervention phải dựa trên lịch sử và hành vi cụ thể của khách hàng đó.
- **Ghi nhận đầy đủ**: Mọi tương tác intervention phải được log vào EspoCRM.
- **Học hỏi từ churn**: Mỗi khách hàng rời bỏ là một bài học — phân tích nguyên nhân để cải thiện sản phẩm và quy trình CS.

---

## 6. Implementation — Triển Khai Trên EspoCRM

### 6.1 Custom Fields cho Contact Entity

Thêm các trường sau vào Contact entity trong EspoCRM:

| Trường | Kiểu dữ liệu | Mô tả |
|--------|-------------|-------|
| `health_score` | Integer (0-100) | Điểm sức khỏe tổng hợp, tính tự động hàng ngày |
| `health_tier` | Enum | `Healthy`, `At Risk`, `Critical`, `Churning` |
| `product_usage_score` | Integer | Điểm thành phần Product Usage |
| `engagement_score` | Integer | Điểm thành phần Engagement |
| `satisfaction_score` | Integer | Điểm thành phần Satisfaction |
| `value_realization_score` | Integer | Điểm thành phần Value Realization |
| `loyalty_score` | Integer | Điểm thành phần Loyalty |
| `last_login_date` | Date | Ngày đăng nhập gần nhất |
| `last_email_open_date` | Date | Ngày mở email gần nhất |
| `last_ea_activation_date` | Date | Ngày kích hoạt EA gần nhất |
| `warning_flags` | Multi-Enum | Các flag cảnh báo đang active |
| `health_score_updated_at` | DateTime | Thời điểm cập nhật health score gần nhất |
| `intervention_status` | Enum | `None`, `In Progress`, `Resolved`, `Escalated` |
| `next_intervention_date` | Date | Ngày cần thực hiện intervention tiếp theo |

### 6.2 Workflow Triggers

Thiết lập các workflow formula trong EspoCRM:

**Workflow: Tính Health Score Hàng Ngày**
```
Scheduler chạy mỗi ngày lúc 06:00 AM:
- Tính toán 5 thành phần từ dữ liệu usage, email, support ticket
- health_score = product_usage_score * 0.30 + engagement_score * 0.25 + satisfaction_score * 0.20 + value_realization_score * 0.15 + loyalty_score * 0.10
- Phân loại health_tier dựa trên health_score
- Nếu tier thay đổi so với hôm qua → tạo notification
```

**Workflow: Cảnh Báo Early Warning**
```
Trigger khi:
- last_login_date > 7 ngày → thêm flag "no_login_7d"
- last_email_open_date > 3 email liên tiếp → thêm flag "no_email_open_3x"
- Support ticket sentiment = negative → thêm flag "negative_ticket"
- last_ea_activation_date > 14 ngày → thêm flag "ea_inactive_14d"
→ Tạo task CS, gửi notification cho agent phụ trách
```

**Workflow: Intervention Reminder**
```
Nếu intervention_status = "In Progress" và next_intervention_date = TODAY:
→ Gửi reminder cho CS Agent qua EspoCRM notification
→ Nếu quá hạn 24h → escalate lên supervisor
```

### 6.3 Dashboard & Reporting

Tạo dashboard trong EspoCRM hiển thị:

- **Health Distribution**: Pie chart phân bố 4 tier
- **Score Trend**: Line chart health score trung bình theo tuần
- **Warning Flags Overview**: Bảng liệt kê các khách hàng có flag đang active
- **Intervention Effectiveness**: Tỷ lệ khách hàng cải thiện sau intervention
- **Churn Prediction**: Danh sách Top 10 khách hàng có nguy cơ cao nhất

---

## 7. Checklist — Danh Sách Kiểm Tra

Trước khi đưa mô hình vào vận hành, xác nhận các mục sau:

### 7.1 Data Readiness

- [ ] **Đủ 5 yếu tố**: Product Usage, Engagement, Satisfaction, Value Realization, Loyalty đều có nguồn dữ liệu?
- [ ] **Dữ liệu usage được sync**: Login log, EA activation log đã được kết nối vào EspoCRM?
- [ ] **Email tracking hoạt động**: Email open/click tracking đã được bật (qua EspoCRM Email hoặc Mailchimp API)?
- [ ] **Support ticket sentiment**: Đã tích hợp sentiment analysis cho support ticket? (Có thể dùng manual tagging ban đầu)
- [ ] **NPS survey**: Đã thiết lập survey tự động gửi định kỳ (30, 60, 90 ngày)?

### 7.2 Model Calibration

- [ ] **Trọng số phù hợp**: Đã test calibration với ít nhất 30 khách hàng thực tế?
- [ ] **Ngưỡng tier hợp lý**: Phân phối khách hàng vào 4 tier có cân đối không? (Không quá 50% Healthy)
- [ ] **Early warning threshold**: Các ngưỡng cảnh báo (7 ngày, 14 ngày, 3 email) đã được kiểm chứng?
- [ ] **False positive rate**: Tỷ lệ cảnh báo sai < 20%?
- [ ] **So sánh actual churn**: Khách hàng đã churn thực tế có score thấp trước đó không?

### 7.3 Intervention Readiness

- [ ] **Kịch bản intervention**: Đã có template email, Zalo message cho từng tier?
- [ ] **CS Agent training**: LinhAn và team đã được training về quy trình intervention?
- [ ] **Escalation path rõ ràng**: Ai xử lý Critical? Ai xử lý Churning?
- [ ] **Offer đặc biệt**: Đã có danh sách offer có thể dùng cho Churning customer?
- [ ] **Tracking intervention**: Đã có cách đo lường hiệu quả của intervention không?

### 7.4 Technical Checklist

- [ ] **Custom fields tạo xong**: Tất cả custom field trong EspoCRM đã được tạo?
- [ ] **Workflow kích hoạt**: Workflow tính health score và cảnh báo đã được bật?
- [ ] **Dashboard hiển thị**: Dashboard health score đã được tạo và chia sẻ?
- [ ] **Notification test**: Đã test notification đến đúng người?
- [ ] **Backup plan**: Nếu hệ thống auto-scoring lỗi, có plan B (manual scoring)?

---

## 8. Tích Hợp — Input & Output Flow

### 8.1 Input Sources

```
┌──────────────────────┐
│  customer-onboarding │───► customer_data (ngày onboarding, sản phẩm đã mua, milestone cam kết)
└──────────────────────┘
┌──────────────────────┐
│  retention           │───► usage_data (login log, EA activation, backtest count)
└──────────────────────┘      interaction_history (email open, click, Zalo chat, webinar attendance)
┌──────────────────────┐
│  EspoCRM             │───► support_ticket (sentiment, resolution time)
└──────────────────────┘      payment_history (on-time, late, failed)
┌──────────────────────┐
│  Survey Tool         │───► NPS, CSAT responses
└──────────────────────┘
```

### 8.2 Output Destinations

```
                               ┌──────────────────────┐
                               │  churn-detection      │
health_score ─────────────────►│  Nhận health_score +  │
risk_assessment ──────────────►│  warning_flags →      │
intervention_plan ────────────►│  kích hoạt campaign   │
                               │  giữ chân tự động     │
                               └──────────────────────┘
                               ┌──────────────────────┐
                               │  LinhAn Dashboard     │
                               │  Hiển thị real-time:  │
                               │  - Health overview    │
                               │  - At Risk / Critical │
                               │  - Intervention tasks │
                               └──────────────────────┘
                               ┌──────────────────────┐
                               │  upsell-engine        │
                               │  Healthy customers →  │
                               │  target upsell/cross- │
                               │  sell campaign        │
                               └──────────────────────┘
```

### 8.3 Tích Hợp với Các Skill Khác

| Skill | Mối quan hệ | Luồng dữ liệu |
|-------|------------|---------------|
| `customer-onboarding` | Input | Cung cấp customer_data (ngày start, sản phẩm, milestone) |
| `retention` | Input | Cung cấp usage_data và interaction_history |
| `churn-detection` | Output | Nhận health_score và risk_assessment để kích hoạt campaign |
| `upsell-engine` | Output | Nhận danh sách Healthy customers để upsell |
| `espocrm-operations` | Dependency | Cần để tạo custom fields, workflow, dashboard |
| `lead-scoring` | Song song | Cùng hệ thống scoring nhưng khác đối tượng (lead vs customer) |

---

## Metadata & Version Control

| Trường | Giá trị |
|--------|--------|
| **Skill Name** | `customer-health-scoring` |
| **Version** | `1.0.0-dev` |
| **Agent** | NguyenNga (Analytics/CS) |
| **Category** | Analytics/CS |
| **Source** | CUSTOMIZE từ citizenjosh/customer-success-skills |
| **Attribution** | Dựa trên citizenjosh/customer-success-skills |
| **License** | MIT |
| **Created** | 2026-06-18 |
| **Dependencies** | `customer-onboarding`, `retention`, `espocrm-operations`, `churn-detection` |
| **EspoCRM Version** | 8.x+ |
| **Last Calibrated** | Chưa — cần chạy calibration cycle đầu tiên với ≥30 khách hàng |

---

> **Lưu ý cho Agent NguyenNga**: Đây là phiên bản `1.0.0-dev` — các trọng số (30/25/20/15/10), ngưỡng tier, và early warning thresholds cần được điều chỉnh sau khi chạy calibration trên dữ liệu thực tế. Luôn theo dõi các chỉ số: false positive rate của early warning, intervention success rate, và actual churn rate so với predicted. Điều chỉnh mỗi quý một lần dựa trên dữ liệu mới nhất.
