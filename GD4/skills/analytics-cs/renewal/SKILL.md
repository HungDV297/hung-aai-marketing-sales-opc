---
name: renewal
description: "Quy trình gia hạn khách hàng: renewal timing, offer, và escalation"
version: 1.0.0-dev
agent: NguyenNga
category: CS
tools:
  - espocrm
inputs:
  - customer_profile
  - subscription_data
  - health_score
outputs:
  - renewal_plan
  - offer_recommendation
  - escalation_decision
---

# Renewal — Quy Trình Gia Hạn Khách Hàng

## 1. Tổng Quan

Renewal là quy trình giúp khách hàng gia hạn membership hoặc khóa học một cách chủ động và có chiến lược. Đây **không phải** là việc chỉ gửi hóa đơn và chờ khách thanh toán. Renewal là một quy trình CS toàn diện, bao gồm: theo dõi thời điểm hết hạn, xây dựng offer phù hợp, chăm sóc trước khi hết hạn, và can thiệp kịp thời khi có nguy cơ mất khách.

Mục tiêu của quy trình renewal:
- Duy trì tỷ lệ giữ chân khách hàng (retention rate) ở mức cao
- Tối đa hóa giá trị vòng đời khách hàng (LTV)
- Đảm bảo khách hàng cảm thấy được trân trọng và nhận được giá trị xứng đáng
- Phát hiện sớm các dấu hiệu churn để can thiệp kịp thời

## 2. Sản Phẩm Cần Renewal

NguyenNga quản lý renewal cho các sản phẩm sau:

### 2.1. OPC Challenge (Hàng Tháng)
- Chu kỳ: 30 ngày
- Hình thức: tự động gia hạn hoặc thủ công
- Giá trị: tham gia thử thách giao dịch hàng tháng
- Đặc điểm: renewal diễn ra hàng tháng, cần theo dõi sát sao

### 2.2. Membership (Tháng/Năm)
- Chu kỳ: tháng hoặc năm
- Hình thức: tự động gia hạn (ưu tiên) hoặc thủ công
- Giá trị: quyền truy cập tài liệu, cộng đồng, công cụ
- Đặc điểm: membership hàng năm có giá trị cao hơn, cần chăm sóc kỹ hơn

### 2.3. Coaching (Theo Gói)
- Chu kỳ: theo gói (3 tháng, 6 tháng, 12 tháng)
- Hình thức: thủ công, có hợp đồng
- Giá trị: coaching 1-1, hỗ trợ cá nhân hóa
- Đặc điểm: renewal gói coaching cần tư vấn trực tiếp, không tự động

## 3. Renewal Timeline

Quy trình renewal được triển khai theo timeline chuẩn hóa, tính từ ngày hết hạn (D-day):

### 3.1. D-60: Gửi Value Recap
- **Hành động:** Gửi email/Zalo tổng kết giá trị khách hàng đã nhận được
- **Nội dung:** 
  - Thành tích nổi bật trong kỳ
  - Kết quả đạt được (số task hoàn thành, profit, kiến thức)
  - Testimonial từ khách hàng tương tự
  - Case study thành công
- **Mục tiêu:** Nhắc nhở khách về giá trị họ đã nhận, tạo cảm giác hài lòng

### 3.2. D-30: Gửi Offer Sớm
- **Hành động:** Gửi offer renewal sớm kèm ưu đãi
- **Nội dung:**
  - Thông báo sắp hết hạn
  - Offer early bird (giảm 10% nếu renew trước 30 ngày)
  - Loyalty bonus (tặng thêm content/feature)
  - Hướng dẫn renewal
- **Mục tiêu:** Khuyến khích renewal sớm, giảm áp lực vào phút cuối

### 3.3. D-14: Check-in
- **Hành động:** Gọi điện/Zalo check-in cá nhân
- **Nội dung:**
  - Hỏi thăm tình hình sử dụng sản phẩm
  - Giải đáp thắc mắc
  - Nhắc nhở về renewal sắp tới
  - Lắng nghe feedback
- **Mục tiêu:** Tương tác cá nhân, xây dựng mối quan hệ, giải quyết vấn đề

### 3.4. D-7: Gửi Reminder
- **Hành động:** Gửi reminder cuối cùng
- **Nội dung:**
  - Nhắc hạn renewal còn 7 ngày
  - Tóm tắt offer hiện tại
  - Link renewal trực tiếp
  - Hỗ trợ nếu cần
- **Mục tiêu:** Tạo urgency, đảm bảo khách không quên

### 3.5. D-1: Thông Báo
- **Hành động:** Thông báo hết hạn vào ngày mai
- **Nội dung:**
  - Nhắc hết hạn trong 24h
  - Offer cuối cùng (nếu có)
  - Hướng dẫn renewal khẩn
- **Mục tiêu:** Cơ hội cuối để giữ chân khách hàng

## 4. Renewal Offer

### 4.1. Early Bird Discount
- **Điều kiện:** Renew trước D-30
- **Ưu đãi:** Giảm 10% giá trị gói
- **Áp dụng:** Tất cả sản phẩm (OPC, Membership, Coaching)
- **Hiển thị:** Trên email offer, Zalo, và CRM

### 4.2. Loyalty Bonus
- **Điều kiện:** Khách hàng đã renew ít nhất 1 lần trước đó
- **Ưu đãi:** Tặng thêm nội dung độc quyền
  - OPC Challenge: tặng thêm 1 tuần coaching nhóm
  - Membership: tặng thêm 1 tháng membership
  - Coaching: tặng thêm 1 buổi coaching
- **Mục tiêu:** Khuyến khích khách hàng trung thành tiếp tục gắn bó

### 4.3. Offer Customization
- Dựa trên customer_profile và subscription_data
- Phân tích lịch sử renewal của khách
- Offer có thể điều chỉnh theo từng đối tượng:
  - Khách mới: tập trung vào early bird
  - Khách trung thành: tập trung vào loyalty bonus
  - Khách có nguy cơ: offer đặc biệt (giảm sâu hơn, tặng thêm dịch vụ)

## 5. Churn Prevention

### 5.1. Health Score Monitoring
- **Ngưỡng:** health_score < 60
- **Hành động:** KHÔNG gửi renewal tự động
- **Quy trình:**
  1. Phát hiện health_score thấp
  2. Gắn cờ trong CRM
  3. Chuyển sang quy trình can thiệp thủ công
  4. Phân tích nguyên nhân health_score thấp
  5. Xây dựng kế hoạch phục hồi

### 5.2. Các Yếu Tố Health Score
- Mức độ tương tác (login, sử dụng sản phẩm)
- Kết quả đạt được (task hoàn thành, profit)
- Feedback sentiment (từ check-in, survey)
- Response rate (email, Zalo)
- Support ticket history (số lượng, severity)

### 5.3. Chiến Lược Can Thiệp
- **Giai đoạn 1 - Cảnh báo (D-60 đến D-45):**
  - Gửi email giáo dục về cách tận dụng sản phẩm
  - Mời tham gia group/event miễn phí
  - Check-in cá nhân để hiểu vấn đề
- **Giai đoạn 2 - Hỗ trợ (D-45 đến D-30):**
  - Coaching 1-1 ngắn
  - Tài liệu hướng dẫn cá nhân hóa
  - Offer đặc biệt (nếu cần)
- **Giai đoạn 3 - Quyết định (D-30 đến D-day):**
  - Đánh giá lại health_score
  - Quyết định có gửi offer renewal không
  - Nếu không: chuẩn bị non-renewal handling

## 6. Non-Renewal Handling

### 6.1. Quy Trình Khi Khách Không Renew
1. **Ghi nhận:** Cập nhật CRM với lý do không renewal
2. **Phân tích:** Phân loại lý do (giá, sản phẩm, hỗ trợ, kết quả, cá nhân)
3. **Feedback:** Gửi survey ngắn để hiểu rõ hơn
4. **Lưu trữ:** Lưu feedback vào CRM để tham khảo sau này

### 6.2. Winback Offer
- **Điều kiện:** Khách hàng có tiềm năng quay lại
- **Offer:**
  - Giảm 20% cho renewal trong vòng 30 ngày sau khi hết hạn
  - Tặng thêm 1 tháng nếu renew trong 7 ngày
  - Coaching miễn phí 1 buổi
- **Theo dõi:** 
  - Check-in sau 30 ngày, 60 ngày, 90 ngày
  - Gửi newsletter và nội dung giá trị
  - Mời tham gia event đặc biệt

### 6.3. Phân Loại Lý Do Không Renew
| Loại | Ví dụ | Hành động |
|------|-------|-----------|
| Giá | Đắt quá, không đủ budget | Offer giảm giá, gói trả góp |
| Sản phẩm | Không phù hợp, khó dùng | Hỗ trợ training, demo tính năng |
| Hỗ trợ | CS không tốt, chậm response | Cải thiện quy trình, xin lỗi |
| Kết quả | Không đạt mục tiêu | Coaching thêm, điều chỉnh kỳ vọng |
| Cá nhân | Thay đổi công việc, tài chính | Tôn trọng, giữ liên hệ |

## 7. CRM Tracking

Các trường cần theo dõi trong EspoCRM:

### 7.1. Thông Tin Renewal
- `renewal_date`: Ngày hết hạn hiện tại
- `renewal_status`: Trạng thái (pending, renewed, expired, lost)
- `renewal_source`: Kênh renewal (email, zalo, website, manual)
- `renewal_offer_sent`: Offer đã gửi
- `renewal_offer_accepted`: Offer được chấp nhận

### 7.2. Lịch Sử Renewal
- `last_renewal_date`: Lần renewal gần nhất
- `renewal_count`: Số lần đã renewal
- `consecutive_renewals`: Số lần renewal liên tiếp
- `total_revenue_renewal`: Tổng doanh thu từ renewal

### 7.3. Tracking Fields
- `health_score`: Điểm sức khỏe (0-100)
- `churn_risk`: Nguy cơ churn (low, medium, high)
- `last_contact_date`: Ngày liên hệ gần nhất
- `value_recap_sent`: Đã gửi value recap (boolean)
- `early_offer_sent`: Đã gửi offer sớm (boolean)
- `reminder_sent`: Đã gửi reminder (boolean)
- `winback_offer_sent`: Đã gửi winback (boolean)

## 8. Checklist Renewal

### 8.1. Trước Khi Gửi Renewal
- [ ] **Đã check health score?**
  - health_score ≥ 60 → gửi renewal tự động
  - health_score < 60 → chuyển can thiệp thủ công
- [ ] **Đã gửi value recap?**
  - Đúng timeline D-60
  - Nội dung cá nhân hóa theo customer_profile
- [ ] **Đã xây dựng offer?**
  - Early bird discount (10%)
  - Loyalty bonus (nếu đủ điều kiện)
  - Custom offer (nếu cần)
- [ ] **Đã kiểm tra subscription_data?**
  - Ngày hết hạn chính xác
  - Sản phẩm và giá trị gói
  - Lịch sử renewal

### 8.2. Trong Quá Trình Renewal
- [ ] **Đã gửi offer sớm?** (D-30)
- [ ] **Đã check-in?** (D-14)
- [ ] **Đã gửi reminder?** (D-7)
- [ ] **Đã thông báo hết hạn?** (D-1)
- [ ] **Đã track response?** (mở email, click link, reply)
- [ ] **Đã cập nhật CRM?** (mọi tương tác)

### 8.3. Sau Khi Renewal
- [ ] **Thành công:**
  - Cập nhật renewal_date mới
  - Gửi email cảm ơn
  - Ghi nhận offer đã dùng
  - Lưu renewal_source
- [ ] **Thất bại:**
  - Ghi nhận lý do
  - Gửi feedback survey
  - Kích hoạt winback process
  - Lưu học kinh nghiệm

## 9. Escalation Process

### 9.1. Khi Nào Cần Escalation
- Khách hàng VIP (top 10% revenue) có nguy cơ churn
- health_score < 30 (nguy cơ cực cao)
- Khiếu nại nghiêm trọng trong quá trình renewal
- Yêu cầu offer đặc biệt ngoài thẩm quyền

### 9.2. Quy Trình Escalation
1. **Phát hiện:** Hệ thống hoặc CS phát hiện dấu hiệu
2. **Báo cáo:** Tạo escalation ticket trong CRM
3. **Phân công:** Gửi lên LinhAn hoặc quản lý
4. **Xử lý:** Quản lý can thiệp trực tiếp
5. **Kết quả:** Cập nhật kết quả vào CRM
6. **Bài học:** Ghi nhận bài học cho quy trình sau

## 10. Metrics & KPI

### 10.1. Renewal Metrics
- **Tỷ lệ renewal:** Số khách renew / Tổng số khách hết hạn
- **Tỷ lệ early renewal:** Renew trước D-30
- **Tỷ lệ churn:** Khách không renew
- **Winback rate:** Khách quay lại sau winback offer

### 10.2. Mục Tiêu
- Tỷ lệ renewal: ≥ 80%
- Tỷ lệ early renewal: ≥ 40%
- Tỷ lệ churn: ≤ 20%
- Winback rate: ≥ 15%

## 11. Lưu Ý Quan Trọng

1. **Cá nhân hóa:** Không gửi template chung chung. Mỗi khách hàng có lịch sử và nhu cầu riêng.
2. **Timeline linh hoạt:** Có thể điều chỉnh timeline dựa trên health_score và loại sản phẩm.
3. **Ghi nhận mọi tương tác:** Mọi cuộc gọi, email, tin nhắn liên quan đến renewal đều phải được ghi vào CRM.
4. **Phối hợp:** Renewal cần sự phối hợp giữa CS, Sales, và Product team.
5. **Học từ dữ liệu:** Phân tích dữ liệu renewal hàng tháng để cải thiện quy trình.

## 12. Attribution

Dựa trên citizenjosh/customer-success-skills. Điều chỉnh cho phù hợp với mô hình kinh doanh và quy trình vận hành của NguyenNga tại GD4.
