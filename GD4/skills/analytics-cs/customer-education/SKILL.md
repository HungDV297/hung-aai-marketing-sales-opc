---
name: customer-education
description: "Chương trình giáo dục khách hàng: tài liệu tự học, webinar, và nội dung gia tăng giá trị"
version: 1.0.0-dev
agent: NguyenNga
category: CS
tools:
  - file
inputs:
  - customer_profile
  - product
  - learning_stage
outputs:
  - education_plan
  - content_recommendation
  - progress_report
---

# Customer Education — Chương Trình Giáo Dục Khách Hàng

## 1. Tổng Quan

Customer Education (Giáo dục khách hàng) là chương trình giúp khách hàng tận dụng tối đa sản phẩm thông qua tài liệu tự học, webinar, và nội dung gia tăng giá trị. Mục tiêu cuối cùng là giảm tỷ lệ churn và tăng giá trị vòng đời khách hàng (LTV) bằng cách đảm bảo khách hàng hiểu rõ và sử dụng hiệu quả sản phẩm.

Tại sao Customer Education quan trọng:
- Khách hàng hiểu sản phẩm → sử dụng nhiều hơn → đạt kết quả tốt hơn → ở lại lâu hơn
- Giảm áp lực support: khách tự giải quyết được các vấn đề cơ bản
- Tăng giá trị cảm nhận: khách thấy sản phẩm có nhiều tính năng hơn họ nghĩ
- Xây dựng cộng đồng: khách hàng học cùng nhau, hỗ trợ nhau

## 2. Nội Đung Giáo Dục

### 2.1. Video Hướng Dẫn
- **Định dạng:** Video ngắn (3-10 phút), màn hình ghi + voiceover
- **Chủ đề:**
  - Hướng dẫn cài đặt và cấu hình
  - Demo tính năng cụ thể
  - Tips & tricks sử dụng sản phẩm
  - Case study thành công
- **Kho lưu trữ:** YouTube private playlist
- **Tần suất:** 2-4 video mỗi tháng

### 2.2. Tip Hàng Tuần
- **Định dạng:** Bài viết ngắn (300-500 từ) hoặc infographic
- **Kênh:** Zalo group, email newsletter
- **Chủ đề:**
  - Mẹo sử dụng sản phẩm
  - Chiến lược giao dịch (cho MQL5)
  - Cách tối ưu multi-agent (cho OPC)
  - Thông tin thị trường
- **Tần suất:** Mỗi tuần 1 tip

### 2.3. Webinar Hàng Tháng
- **Định dạng:** Live session 45-60 phút trên Zoom/Google Meet
- **Chủ đề:**
  - Training chuyên sâu về tính năng mới
  - Q&A với chuyên gia
  - Chia sẻ từ khách hàng thành công
  - Workshop thực hành
- **Lịch:** Tuần thứ 2 hàng tháng
- **Ghi hình:** Lưu lại cho khách không xem trực tiếp

### 2.4. Case Study
- **Định dạng:** Bài viết chi tiết (1000-2000 từ) kèm số liệu
- **Nội dung:**
  - Hành trình khách hàng từ khi bắt đầu
  - Khó khăn và cách vượt qua
  - Kết quả đạt được (số liệu cụ thể)
  - Bài học kinh nghiệm
- **Mục tiêu:** Truyền cảm hứng và minh chứng giá trị sản phẩm

## 3. Learning Path Theo Sản Phẩm

### 3.1. MQL5 — Learning Path

#### Beginner Level (Cài Đặt & Làm Quen)
- **Mục tiêu:** Khách có thể cài đặt và chạy được EA cơ bản
- **Nội dung:**
  - Bài 1: Giới thiệu MetaTrader 5 và cài đặt
  - Bài 2: Cấu trúc tài khoản và các loại lệnh
  - Bài 3: Cài đặt EA đầu tiên lên chart
  - Bài 4: Hiểu về risk management cơ bản
  - Bài 5: Chạy backtest đầu tiên
- **Thời gian:** 1-2 tuần
- **Đánh giá:** Quiz cuối khóa, thực hành chạy EA demo

#### Intermediate Level (Cấu Hình EA)
- **Mục tiêu:** Khách có thể tùy chỉnh và tối ưu EA theo chiến lược riêng
- **Nội dung:**
  - Bài 1: Các tham số EA và cách điều chỉnh
  - Bài 2: Tối ưu hóa tham số (optimization)
  - Bài 3: Multi-timeframe analysis
  - Bài 4: Kết hợp nhiều indicator
  - Bài 5: Quản lý vốn nâng cao
- **Thời gian:** 2-3 tuần
- **Đánh giá:** Dự án thực hành: cấu hình EA cho tài khoản demo

#### Advanced Level (Tối Ưu & Mở Rộng)
- **Mục tiêu:** Khách có thể xây dựng hệ thống giao dịch hoàn chỉnh
- **Nội dung:**
  - Bài 1: Xây dựng portfolio EA
  - Bài 2: Stress testing và drawdown management
  - Bài 3: Tích hợp tin tức và sự kiện
  - Bài 4: Automated risk management
  - Bài 5: Performance monitoring và adjustment
- **Thời gian:** 3-4 tuần
- **Đánh giá:** Dự án cuối khóa: hệ thống giao dịch hoàn chỉnh

### 3.2. OPC — Learning Path

#### Onboard Level (Làm Quen Tool)
- **Mục tiêu:** Khách hiểu được OPC là gì và cách sử dụng cơ bản
- **Nội dung:**
  - Bài 1: OPC Challenge là gì? Lợi ích và cách hoạt động
  - Bài 2: Đăng ký và thiết lập tài khoản
  - Bài 3: Giao diện OPC và các tính năng chính
  - Bài 4: Kết nối với MT5 và tài khoản giao dịch
  - Bài 5: Dashboard: hiểu các chỉ số cơ bản
- **Thời gian:** 1 tuần
- **Đánh giá:** Hoàn thành thiết lập và chạy OPC lần đầu

#### Basic Level (Task Đầu Tiên)
- **Mục tiêu:** Khách có thể tạo và chạy task OPC đầu tiên
- **Nội dung:**
  - Bài 1: Task là gì? Các loại task trong OPC
  - Bài 2: Tạo task đầu tiên: thiết lập tham số
  - Bài 3: Chạy task và đọc kết quả
  - Bài 4: Phân tích performance task
  - Bài 5: Điều chỉnh task dựa trên kết quả
- **Thời gian:** 1-2 tuần
- **Đánh giá:** Hoàn thành và phân tích 1 task OPC

#### Advanced Level (Multi-Agent)
- **Mục tiêu:** Khách có thể xây dựng và quản lý nhiều agent cùng lúc
- **Nội dung:**
  - Bài 1: Multi-agent là gì? Khi nào cần dùng
  - Bài 2: Thiết lập và cấu hình nhiều agent
  - Bài 3: Chiến lược phân bổ vốn giữa các agent
  - Bài 4: Monitoring và điều phối multi-agent
  - Bài 5: Tối ưu hóa hiệu suất tổng thể
- **Thời gian:** 2-3 tuần
- **Đánh giá:** Hệ thống multi-agent hoàn chỉnh chạy trên demo

## 4. Delivery Channels

### 4.1. Group Zalo
- **Mục đích:** Tương tác hàng ngày, tip nhanh, thông báo
- **Nội dung:**
  - Tip hàng tuần
  - Thông báo webinar sắp diễn ra
  - Chia sẻ case study ngắn
  - Q&A nhanh
- **Tần suất:** 3-5 tin/tuần
- **Quản lý:** Tránh spam, tập trung vào nội dung giá trị

### 4.2. Email
- **Mục đích:** Nội dung chuyên sâu, tài liệu đính kèm
- **Nội dung:**
  - Newsletter hàng tuần
  - Tài liệu learning path
  - Case study chi tiết
  - Recording webinar
- **Tần suất:** 1-2 email/tuần
- **Quản lý:** Phân loại theo trình độ và sản phẩm

### 4.3. YouTube Private Playlist
- **Mục đích:** Kho video hướng dẫn tập trung
- **Nội dung:**
  - Video hướng dẫn theo learning path
  - Recording webinar
  - Demo tính năng
- **Quản lý:** Sắp xếp theo playlist cho từng sản phẩm và trình độ

## 5. Tracking & Đánh Giá

### 5.1. Theo Dõi Bài Học Đã Xem
- **Nội dung theo dõi:**
  - Bài học nào khách đã xem
  - Thời gian xem (xem hết hay chỉ xem một phần)
  - Số lần xem lại
  - Bài học đã bỏ qua
- **Công cụ:** YouTube analytics, CRM tracking

### 5.2. Quiz Score
- **Mục đích:** Đánh giá mức độ hiểu bài
- **Hình thức:** Quiz ngắn (5-10 câu) sau mỗi level
- **Thang điểm:** 0-100
- **Ngưỡng đạt:** ≥ 70% để chuyển level tiếp theo
- **Xử lý:** Nếu < 70%, đề xuất xem lại bài học

### 5.3. Progress %
- **Công thức:** (Số bài học đã hoàn thành / Tổng số bài học) × 100
- **Theo dõi:** Cập nhật trong CRM sau mỗi bài học
- **Báo cáo:**
  - Progress theo từng khách hàng
  - Progress trung bình theo sản phẩm
  - Tỷ lệ hoàn thành learning path

## 6. Checklist

### 6.1. Trước Khi Xây Dựng Education Plan
- [ ] **Đã có education plan?**
  - Xác định mục tiêu học tập cho khách
  - Lộ trình học theo trình độ (Beginner/Intermediate/Advanced)
  - Timeline và milestones cụ thể
- [ ] **Nội dung đúng trình độ?**
  - Đánh giá trình độ hiện tại của khách
  - Chọn level phù hợp (không quá dễ, không quá khó)
  - Điều chỉnh nội dung theo learning_stage
- [ ] **Đã chọn đúng sản phẩm?**
  - MQL5: learning path MQL5
  - OPC: learning path OPC
  - Phân loại rõ ràng

### 6.2. Trong Quá Trình Giáo Dục
- [ ] **Đã gửi tài liệu đúng hạn?**
  - Video: theo lịch learning path
  - Tip hàng tuần: đúng ngày
  - Webinar: thông báo trước 7 ngày
- [ ] **Đã track progress?**
  - Bài học đã xem
  - Quiz score
  - Progress %
- [ ] **Đã tương tác với khách?**
  - Hỏi thăm tiến độ học tập
  - Giải đáp thắc mắc
  - Khuyến khích hoàn thành bài học

### 6.3. Sau Khi Hoàn Thành
- [ ] **Đã đánh giá kết quả?**
  - Quiz cuối khóa đạt yêu cầu?
  - Khách đã áp dụng được kiến thức?
  - Cần học tiếp level cao hơn?
- [ ] **Đã cập nhật CRM?**
  - learning_stage mới
  - Progress cuối cùng
  - Quiz score
- [ ] **Đã chuyển tiếp?**
  - Lên level tiếp theo (nếu đạt)
  - Học lại (nếu chưa đạt)
  - Kết hợp với retention plan

## 7. Tích Hợp Với Các Quy Trình Khác

### 7.1. Input Từ Onboarding
- **Thông tin:**
  - Sản phẩm khách đã mua (MQL5, OPC, Coaching)
  - Trình độ ban đầu của khách
  - Mục tiêu khách muốn đạt được
- **Sử dụng:** Xác định learning path phù hợp ngay từ đầu

### 7.2. Output Cho Retention
- **Thông tin:**
  - Progress học tập của khách
  - Mức độ tương tác với nội dung
  - Kết quả quiz và đánh giá
- **Sử dụng:**
  - Khách có progress tốt → ít nguy cơ churn
  - Khách progress chậm → cần can thiệp (xem health_score)
  - Khách hoàn thành learning path → sẵn sàng cho nội dung nâng cao

### 7.3. Tích Hợp Với Renewal
- Khách có progress tốt → dễ renewal hơn
- Dùng education content như loyalty bonus
- Giới thiệu learning path mới như lý do renewal

### 7.4. Tích Hợp Với VoC
- Feedback về nội dung giáo dục → cải thiện chất lượng
- Sentiment từ khách học tập → đánh giá hiệu quả education
- NPS của khách đã qua education → so sánh với khách chưa học

## 8. Content Calendar

### 8.1. Lịch Hàng Tháng
| Tuần | Hoạt động | Nội dung |
|------|-----------|----------|
| 1 | Video mới | Video hướng dẫn theo learning path |
| 2 | Webinar | Training/Q&A hàng tháng |
| 3 | Video mới | Demo tính năng/Case study |
| 4 | Tip tuần × 2 + Case study | Bài viết chuyên sâu |

### 8.2. Lịch Hàng Quý
| Tháng | Hoạt động | Nội dung |
|-------|-----------|----------|
| Đầu quý | Review & Update | Cập nhật learning path, nội dung mới |
| Giữa quý | Special event | Workshop đặc biệt hoặc khách mời |
| Cuối quý | Đánh giá | Review progress khách hàng, điều chỉnh kế hoạch |

## 9. Metrics & KPI

### 9.1. Education Metrics
- **Completion rate:** % khách hoàn thành learning path ≥ 60%
- **Quiz pass rate:** % khách đạt quiz ≥ 70%
- **Content engagement:** % khách xem ≥ 80% video
- **Webinar attendance:** ≥ 30% khách mời tham dự

### 9.2. Impact Metrics
- **Churn rate của khách đã qua education:** Giảm 20% so với khách chưa qua
- **Support ticket giảm:** Giảm 30% ticket từ khách đã học
- **NPS của khách đã học:** Cao hơn 10 điểm so với khách chưa học
- **Renewal rate:** Cao hơn 15% ở nhóm đã hoàn thành learning path

## 10. Vai Trò Của NguyenNga

### 10.1. Xây Dựng Nội Dung
- Phối hợp với Product team để tạo video hướng dẫn
- Viết tip hàng tuần và case study
- Tổ chức và dẫn webinar

### 10.2. Theo Dõi & Hỗ Trợ
- Theo dõi progress từng khách hàng
- Gửi nhắc nhở khi khách chậm tiến độ
- Hỗ trợ giải đáp thắc mắc trong quá trình học
- Điều chỉnh learning path khi cần

### 10.3. Báo Cáo
- Báo cáo progress hàng tháng cho LinhAn
- Đề xuất cải thiện nội dung dựa trên dữ liệu
- Phân tích tác động của education lên retention và renewal

## 11. Lưu Ý Quan Trọng

1. **Cá nhân hóa:** Mỗi khách có trình độ và tốc độ học khác nhau. Tôn trọng nhịp độ của từng người.
2. **Giá trị thực tế:** Nội dung phải có tính ứng dụng cao, không lý thuyết suông.
3. **Liên tục cập nhật:** Sản phẩm thay đổi, nội dung giáo dục cũng phải thay đổi theo.
4. **Đo lường:** Luôn đo lường hiệu quả để biết nội dung nào tốt, nội dung nào cần cải thiện.
5. **Kết hợp:** Education không đứng riêng — nó là một phần của customer journey tổng thể.

## 12. Attribution

Dựa trên citizenjosh/customer-success-skills. Điều chỉnh cho phù hợp với mô hình kinh doanh và quy trình vận hành của NguyenNga tại GD4.
