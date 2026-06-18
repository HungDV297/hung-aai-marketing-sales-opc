---
name: voice-of-customer
description: "Thu thập, phân tích và tổng hợp phản hồi khách hàng: survey, sentiment analysis, và insight generation"
version: 1.0.0-dev
agent: NguyenNga
category: CS
tools:
  - espocrm
inputs:
  - survey_data
  - support_tickets
  - interaction_logs
outputs:
  - voc_report
  - sentiment_trend
  - action_items
---

# Voice of Customer — Thu Thập & Phân Tích Phản Hồi Khách Hàng

## 1. Tổng Quan

Voice of Customer (VoC) là quy trình thu thập phản hồi khách hàng một cách có hệ thống, phân tích để hiểu rõ nhu cầu, mong muốn và trải nghiệm của khách hàng, từ đó đưa ra các hành động cải thiện sản phẩm và dịch vụ. Đây là công cụ quan trọng giúp NguyenNga hiểu khách hàng đang nghĩ gì, cảm thấy thế nào, và cần gì.

Mục tiêu của quy trình VoC:
- Nắm bắt chính xác cảm nhận của khách hàng về sản phẩm và dịch vụ
- Phát hiện sớm các vấn đề tiềm ẩn trước khi chúng trở thành lý do churn
- Cung cấp dữ liệu định lượng và định tính cho việc ra quyết định
- Xây dựng văn hóa lấy khách hàng làm trung tâm

## 2. Nguồn Dữ Liệu

### 2.1. NPS Survey (Hàng Tháng)
- **Tần suất:** Hàng tháng, gửi vào tuần thứ 2
- **Kênh:** Email + Zalo
- **Câu hỏi chính:** "Khả năng bạn giới thiệu sản phẩm cho bạn bè/đồng nghiệp?"
- **Thang điểm:** 0-10
- **Phân loại:**
  - Promoter (9-10): Khách hàng trung thành
  - Passive (7-8): Khách hàng hài lòng nhưng không nhiệt tình
  - Detractor (0-6): Khách hàng không hài lòng
- **Câu hỏi mở:** "Lý do chính cho điểm số của bạn?"

### 2.2. CSAT Sau Mỗi Support Ticket
- **Tần suất:** Sau mỗi ticket được đóng
- **Kênh:** Email tự động từ EspoCRM
- **Câu hỏi chính:** "Bạn hài lòng với hỗ trợ nhận được?"
- **Thang điểm:** 1-5 sao
- **Câu hỏi mở:** "Chúng tôi có thể làm gì tốt hơn?"

### 2.3. Feedback Từ Check-in Call
- **Tần suất:** Theo lịch check-in (xem skill renewal)
- **Kênh:** Ghi chép thủ công từ cuộc gọi
- **Nội dung:**
  - Cảm nhận chung về sản phẩm
  - Khó khăn đang gặp phải
  - Mong muốn cải thiện
  - Kỳ vọng trong tương lai
- **Xử lý:** CS ghi nhận vào CRM sau mỗi cuộc gọi

### 2.4. Feedback Từ Group Chat
- **Tần suất:** Liên tục, theo dõi hàng ngày
- **Kênh:** Zalo group, Telegram
- **Nội dung:**
  - Câu hỏi, thắc mắc từ khách hàng
  - Phản hồi tự nhiên về sản phẩm
  - Góp ý cải tiến
  - Khen ngợi hoặc phàn nàn
- **Xử lý:** Tổng hợp hàng tuần, gắn tag sentiment

### 2.5. Feedback Từ Email
- **Tần suất:** Khi khách hàng chủ động gửi email
- **Kênh:** Email support
- **Nội dung:**
  - Yêu cầu hỗ trợ
  - Góp ý sản phẩm
  - Phàn nàn hoặc khen ngợi
- **Xử lý:** Ghi nhận vào CRM, phân loại sentiment

## 3. Sentiment Analysis

### 3.1. Phân Loại Sentiment
| Sentiment | Mô tả | Điểm |
|-----------|-------|------|
| Positive | Khách hàng hài lòng, khen ngợi | 2 |
| Neutral | Khách hàng bình thường, không cảm xúc mạnh | 1 |
| Negative | Khách hàng không hài lòng, phàn nàn | 0 |

### 3.2. Tag Theo Chủ Đề
Mỗi feedback được gắn ít nhất một tag chủ đề:

| Tag | Mô tả | Ví dụ |
|-----|-------|-------|
| Sản phẩm | Về tính năng, chất lượng sản phẩm | "EA chạy chậm quá" |
| Hỗ trợ | Về chất lượng CS, support | "CS trả lời nhanh" |
| Giá | Về giá cả, chi phí | "Hơi đắt so với thị trường" |
| Kết quả | Về kết quả đạt được | "Tôi đã có lợi nhuận" |
| Giao diện | Về UX/UI | "Khó tìm tính năng" |
| Cộng đồng | Về group, tương tác | "Group sôi nổi quá" |
| Khác | Các vấn đề khác | |

### 3.3. Quy Trình Sentiment Analysis
1. **Thu thập:** Gom tất cả feedback từ các nguồn
2. **Phân loại:** Xác định sentiment (Positive/Neutral/Negative)
3. **Gắn tag:** Gán chủ đề cho từng feedback
4. **Tổng hợp:** Tính % từng sentiment theo tháng
5. **Xu hướng:** So sánh với tháng trước, phát hiện thay đổi
6. **Báo cáo:** Tạo báo cáo sentiment hàng tháng

## 4. NPS Survey Schedule

### 4.1. Lịch Gửi Survey
| Thời điểm | Đối tượng | Mục tiêu |
|-----------|-----------|----------|
| Tháng 1 (Post-onboarding) | Khách mới | Đo lường trải nghiệm onboarding |
| Tháng 3 | Khách sau 3 tháng | Đo lường mức độ hài lòng giữa kỳ |
| Tháng 6 | Khách sau 6 tháng | Đo lường retention giữa năm |
| Tháng 12 | Khách sau 12 tháng | Đo lường retention cuối năm |

### 4.2. Quy Trình Gửi NPS Survey
1. **Chuẩn bị:** Tạo survey template trong EspoCRM
2. **Target:** Lọc khách hàng đến hạn gửi survey
3. **Gửi:** Gửi qua email + Zalo (tăng response rate)
4. **Reminder:** Gửi nhắc sau 3 ngày nếu chưa trả lời
5. **Thu thập:** Tự động ghi nhận response vào CRM
6. **Phân tích:** Tính NPS score và phân loại

### 4.3. Công Thức Tính NPS
```
NPS = %Promoter - %Detractor
```
- NPS > 50: Tuyệt vời
- NPS 30-50: Tốt
- NPS 0-30: Trung bình
- NPS < 0: Cần cải thiện

## 5. Insight Generation

### 5.1. Quy Trình Tổng Hợp Feedback
1. **Thu thập hàng tuần:** Gom tất cả feedback mới
2. **Phân tích hàng tuần:**
   - Đếm số lượng feedback theo sentiment
   - Đếm số lượng feedback theo tag
   - Phát hiện vấn đề nổi bật
3. **Tổng hợp hàng tháng:**
   - Tổng hợp tất cả feedback trong tháng
   - Tính toán các chỉ số (NPS, CSAT, sentiment %)
   - Xác định top 3 vấn đề cần cải thiện
4. **Báo cáo hàng tháng:**
   - Gửi báo cáo VoC cho LinhAn
   - Đề xuất hành động cụ thể
   - Theo dõi tiến độ cải thiện

### 5.2. Top 3 Improvement Suggestions
Mỗi tháng, từ dữ liệu VoC, NguyenNga tổng hợp:
1. **Vấn đề #1:** Mô tả vấn đề được feedback nhiều nhất
   - Số lượng feedback liên quan
   - Sentiment chủ đạo
   - Đề xuất cải thiện
2. **Vấn đề #2:** Mô tả vấn đề được feedback nhiều thứ hai
   - Số lượng feedback liên quan
   - Sentiment chủ đạo
   - Đề xuất cải thiện
3. **Vấn đề #3:** Mô tả vấn đề được feedback nhiều thứ ba
   - Số lượng feedback liên quan
   - Sentiment chủ đạo
   - Đề xuất cải thiện

### 5.3. Báo Cáo LinhAn
Nội dung báo cáo hàng tháng:
- **Executive Summary:** Tổng quan tình hình VoC trong tháng
- **NPS Report:** Điểm NPS, phân bố Promoter/Passive/Detractor
- **CSAT Report:** Điểm CSAT trung bình, xu hướng
- **Sentiment Trend:** Biểu đồ sentiment theo tuần trong tháng
- **Top Issues:** Top 3 vấn đề cần cải thiện
- **Action Items:** Các hành động cụ thể và người phụ trách
- **Appendix:** Dữ liệu chi tiết (có thể tham khảo khi cần)

## 6. CRM Tracking

Các trường cần theo dõi trong EspoCRM:

### 6.1. Survey Tracking
- `last_survey_date`: Ngày gửi survey gần nhất
- `last_survey_type`: Loại survey (NPS, CSAT)
- `survey_response_date`: Ngày khách trả lời
- `survey_response_rate`: Tỷ lệ trả lời survey

### 6.2. NPS Tracking
- `nps_score`: Điểm NPS gần nhất
- `nps_category`: Phân loại (Promoter/Passive/Detractor)
- `nps_trend`: Xu hướng NPS theo thời gian
- `nps_reason`: Lý do khách đưa ra (câu hỏi mở)

### 6.3. Sentiment Tracking
- `sentiment`: Sentiment hiện tại (Positive/Neutral/Negative)
- `sentiment_score`: Điểm sentiment (0-100)
- `sentiment_trend`: Xu hướng sentiment
- `feedback_tags`: Các tag chủ đề đã gắn

### 6.4. Interaction Tracking
- `last_interaction_date`: Ngày tương tác gần nhất
- `last_interaction_type`: Loại tương tác (call, email, chat)
- `interaction_sentiment`: Sentiment của tương tác
- `interaction_notes`: Ghi chép chi tiết

## 7. Checklist

### 7.1. Trước Khi Gửi Survey
- [ ] **Đã xác định đối tượng?**
  - Khách mới (tháng 1)
  - Khách giữa kỳ (tháng 3, 6)
  - Khách cuối năm (tháng 12)
- [ ] **Đã kiểm tra template survey?**
  - NPS survey: câu hỏi chính + câu hỏi mở
  - CSAT survey: rating + câu hỏi mở
- [ ] **Đã kiểm tra kênh gửi?**
  - Email: template đã được review
  - Zalo: nội dung phù hợp với platform

### 7.2. Trong Quá Trình Thu Thập
- [ ] **Đã gửi survey đúng lịch?**
  - Đúng thời điểm theo lịch
  - Đã gửi reminder sau 3 ngày
- [ ] **Đã theo dõi response rate?**
  - Tỷ lệ response có đạt mục tiêu không
  - Cần gửi reminder thêm không
- [ ] **Đã ghi nhận response?**
  - Tự động từ EspoCRM
  - Thủ công cho feedback ngoài survey

### 7.3. Sau Khi Thu Thập
- [ ] **Đã phân tích sentiment?**
  - Phân loại Positive/Neutral/Negative
  - Gắn tag chủ đề cho từng feedback
- [ ] **Đã tổng hợp dữ liệu?**
  - Tính NPS score
  - Tính CSAT trung bình
  - Thống kê sentiment %
- [ ] **Đã tạo insight report?**
  - Xác định top 3 vấn đề
  - Đề xuất hành động cải thiện
  - Gửi báo cáo LinhAn

## 8. Sentiment Trend Analysis

### 8.1. Theo Dõi Xu Hướng
- **Hàng tuần:** Cập nhật sentiment của feedback mới
- **Hàng tháng:** Tính toán % từng sentiment, so sánh với tháng trước
- **Hàng quý:** Đánh giá xu hướng dài hạn

### 8.2. Phát Hiện Dị Thường
- Sentiment đột ngột giảm mạnh → kiểm tra nguyên nhân
- Một tag chủ đề xuất hiện nhiều bất thường → điều tra
- NPS giảm > 10 điểm so với tháng trước → báo cáo khẩn

### 8.3. Báo Cáo Xu Hướng
- Biểu đồ sentiment theo thời gian
- Biểu đồ NPS theo thời gian
- Word cloud từ feedback mở
- Bảng top tags theo tháng

## 9. Action Items & Follow-up

### 9.1. Phân Loại Action Items
| Mức độ | Mô tả | Thời gian xử lý |
|--------|-------|-----------------|
| Critical | Ảnh hưởng lớn đến nhiều khách | Trong 24h |
| High | Vấn đề quan trọng | Trong 3 ngày |
| Medium | Cần cải thiện | Trong 1 tuần |
| Low | Có thể làm sau | Trong 2 tuần |

### 9.2. Quy Trình Follow-up
1. **Xác định:** Từ insight report, xác định action items
2. **Phân công:** Giao người phụ trách
3. **Thực hiện:** Triển khai hành động cải thiện
4. **Kiểm tra:** Đánh giá hiệu quả sau khi thực hiện
5. **Đóng:** Cập nhật kết quả, đóng action item
6. **Học:** Ghi nhận bài học cho quy trình VoC

## 10. Metrics & KPI

### 10.1. VoC Metrics
- **Response rate survey:** ≥ 30%
- **NPS score:** ≥ 40
- **CSAT score:** ≥ 4.0/5.0
- **Sentiment Positive %:** ≥ 60%
- **Time to insight:** ≤ 7 ngày sau khi thu thập

### 10.2. Action Item Metrics
- **Action item completion rate:** ≥ 80%
- **Time to resolve critical:** ≤ 24h
- **Time to resolve high:** ≤ 3 ngày
- **Customer feedback loop closure:** ≥ 90%

## 11. Lưu Ý Quan Trọng

1. **Phản hồi khách:** Luôn cảm ơn khách hàng đã dành thời gian feedback, kể cả feedback tiêu cực.
2. **Bảo mật:** Thông tin khách hàng và feedback cá nhân phải được bảo mật.
3. **Không thiên vị:** Phân tích sentiment khách quan, không bỏ qua feedback tiêu cực.
4. **Hành động:** Insight không có giá trị nếu không có hành động. Luôn có action items kèm theo.
5. **Liên tục:** VoC là quy trình liên tục, không phải một lần. Luôn thu thập và cải thiện.

## 12. Tích Hợp Với Các Skill Khác

- **Renewal:** Dữ liệu VoC (sentiment, NPS) là input quan trọng cho chiến lược renewal
- **Customer Education:** Feedback từ VoC giúp điều chỉnh nội dung giáo dục khách hàng
- **Onboarding:** VoC post-onboarding giúp cải thiện quy trình onboarding
- **Support:** CSAT từ support tickets giúp đánh giá chất lượng CS

## 13. Attribution

Dựa trên citizenjosh/customer-success-skills. Điều chỉnh cho phù hợp với mô hình kinh doanh và quy trình vận hành của NguyenNga tại GD4.
