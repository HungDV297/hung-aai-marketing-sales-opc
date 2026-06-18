---
title: "Dataset Customer Success - GĐ6 Test NguyenNga"
description: "Bộ dữ liệu giả lập Customer Success dành cho test GĐ6 - NguyenNga đánh giá Hùng AAI"
target_agents: [nguyen-nga]
created_at: "2026-06-18"
language: vi
---

# Dataset Customer Success — GĐ6 Test NguyenNga

> **Mục tiêu:** Đánh giá năng lực phân tích Customer Success của **NguyenNga** đối với **Hùng AAI**.
> Ngữ cảnh: Hùng AAI là CSM phụ trách 3 khách hàng Won trong tháng 6/2026.

---

## 1. Hồ sơ 3 khách hàng Won (giả lập)

### 🏢 Khách hàng A — SME Trading Enterprise

| Thuộc tính | Giá trị |
|---|---|
| **Tên khách hàng** | Công ty TNHH Giao Dịch Đông Nam |
| **Ngành** | SME — Doanh nghiệp vừa và nhỏ, chuyên giao dịch tài chính |
| **Gói dịch vụ** | Auto Trading System Setup (ATS) |
| **Ngày onboard** | 01/06/2026 |
| **Health Score hiện tại** | 8/10 |
| **Số support tickets (30 ngày)** | 3 tickets |
| **Usage metrics (30 ngày)** | Hệ thống chạy 22/30 ngày; trung bình 6.5 giờ giao dịch/ngày; 85% thời gian uptime |
| **Ngày hết hạn hợp đồng** | 01/07/2026 (sắp renew) |
| **ARR** | 180.000.000 VND/năm |

### 🧑‍💻 Khách hàng B — Freelance Trader FTMO

| Thuộc tính | Giá trị |
|---|---|
| **Tên khách hàng** | Nguyễn Hoàng Phúc |
| **Ngành** | Freelancer — Trader tự do, thi FTMO Challenge |
| **Gói dịch vụ** | FTMO Accelerator Package |
| **Ngày onboard** | 15/05/2026 |
| **Health Score hiện tại** | 3/10 |
| **Số support tickets (30 ngày)** | 12 tickets (tăng 300% so với tháng trước: 3 tickets) |
| **Usage metrics (30 ngày)** | Đăng nhập giảm 70% (chỉ 9/30 ngày); thời gian sử dụng giảm từ 4.2 giờ/ngày xuống 1.1 giờ/ngày |
| **Gói dịch vụ hiện tại** | FTMO Accelerator Pro — 2.500.000 VND/tháng |

### 🏛️ Khách hàng C — Broker MQL5

| Thuộc tính | Giá trị |
|---|---|
| **Tên khách hàng** | Sàn Giao Dịch Thái Bình Dương (Pacific Broker) |
| **Ngành** | Broker — Sàn giao dịch ngoại hối |
| **Gói dịch vụ** | MQL5 Development Suite |
| **Ngày onboard** | 01/04/2026 |
| **Health Score hiện tại** | 2/10 |
| **Số support tickets (30 ngày)** | 1 ticket (yêu cầu hỗ trợ kỹ thuật tháng 4 — không có tickets nào sau đó) |
| **Usage metrics** | Không đăng nhập hệ thống từ ngày 20/04/2026 (hơn 60 ngày không tương tác) |
| **Email engagement** | 0% — Không mở bất kỳ email nào từ team CS (8 email đã gửi) |

---

## 2. Health Score Data Points (30 ngày, thang 1-10)

### 📊 Khách hàng A — SME Trading Enterprise

| Ngày | Health Score | Ghi chú |
|---|---|---|
| 01/06 | 7 | Onboarding thành công, team kỹ thuật support tốt |
| 07/06 | 8 | Hệ thống ATS chạy ổn định, khách hài lòng |
| 14/06 | 9 | Performance vượt kỳ vọng, khách yêu cầu thêm tính năng phân tích |
| 21/06 | 8 | Một số gián đoạn nhỏ do bảo trì hệ thống |
| 28/06 | **8** | Ổn định trở lại, khách đang cân nhắc renew |

### 📊 Khách hàng B — Freelance Trader FTMO

| Ngày | Health Score | Ghi chú |
|---|---|---|
| 15/05 | 9 | Onboarding, khách hàng hào hứng, đặt mục tiêu pass FTMO Challenge |
| 22/05 | 7 | Bắt đầu gặp khó với chiến lược giao dịch, gọi support 2 lần |
| 29/05 | 5 | Không pass vòng FTMO Challenge đầu tiên, thất vọng |
| 05/06 | 4 | Giảm tương tác, bỏ lỡ 2 buổi coaching |
| 14/06 | **3** | Chỉ log in 1 lần trong tuần, không trả lời email CS |

### 📊 Khách hàng C — Broker MQL5

| Ngày | Health Score | Ghi chú |
|---|---|---|
| 01/04 | 8 | Onboarding, đội dev MQL5 bắt đầu custom indicator |
| 10/04 | 6 | Gặp vấn đề tương thích với MT5 build mới, cần hotfix |
| 20/04 | 5 | Fix xong nhưng khách không phản hồi, im lặng |
| 10/05 | 3 | Không đăng nhập 20 ngày, email không phản hồi |
| 01/06 | **2** | Hoàn toàn mất kết nối, nguy cơ churn cao |

---

## 3. Tín hiệu rủi ro Churn (Churn Risk Signals)

### 🚩 Tín hiệu 1: Khách hàng B — Freelance Trader FTMO

**Mô tả tình huống:**
- **Usage giảm 70%:** Từ 30 ngày đầu (15/05 - 14/06) có 22 ngày đăng nhập, giảm xuống còn 9 ngày trong tháng qua.
- **Support ticket tăng 300%:** Từ 3 tickets/tháng lên 12 tickets/tháng, tập trung vào chủ đề "không pass FTMO Challenge", "cần refund".
- **Tâm lý:** Khách hàng thể hiện sự thất vọng qua live chat: *"Tôi đã đầu tư nhiều thời gian mà không đạt kết quả, có thể tôi không phù hợp với trading"*.
- **Nguy cơ:** Churn trong vòng 14 ngày nếu không có can thiệp.

**Expected output cho NguyenNga:**
> ✅ Phát hiện signal: usage giảm + ticket tăng đột biến.
> ✅ Đề xuất hành động: Gọi điện trực tiếp (không email) cho Nguyễn Hoàng Phúc, offer 1 buổi coaching 1:1 miễn phí với senior trader, kích hoạt chế độ "FTMO retake support" bao gồm phân tích lý do fail challenge trước đó.
> ✅ Cập nhật health score và set alert "Churn Critical" trong CRM.

### 🚩 Tín hiệu 2: Khách hàng C — Broker MQL5

**Mô tả tình huống:**
- **Không renew sau 60 ngày:** Kể từ 20/04/2026, không có bất kỳ hoạt động đăng nhập nào. Hợp đồng MQL5 Development Suite còn 60 ngày trước khi hết hạn.
- **Không mở email:** 8 email CS đã gửi bao gồm: welcome series (2), product update (3), check-in (2), renewal reminder (1). Tỷ lệ mở: 0%.
- **Im lặng tuyệt đối:** Không trả lời SMS, không pick up cuộc gọi từ hotline CS.
- **Nguyên nhân tiềm ẩn:** Sự cố tương thích MT5 chưa được giải quyết triệt để; khách có thể đã chuyển sang đối thủ hoặc nội bộ tự phát triển.

**Expected output cho NguyenNga:**
> ✅ Phát hiện signal: zero engagement > 60 ngày, email mở 0%.
> ✅ Đề xuất hành động: Escalation lên QA Lead để verify chất lượng MQL5 code đã bàn giao. Gửi email "break-up" kèm survey lý do rời bỏ với gift card 500K VND nếu phản hồi. Chuẩn bị kịch bản win-back với discount 20% cho gói Enterprise.
> ✅ Đánh giá mức độ ưu tiên: Trung bình — tập trung nguồn lực vào khách hàng B trước, vì B còn cơ hội cứu.

---

## 4. Kịch bản Renewal (Renewal Scenario)

### 🔄 Khách hàng A — SME Trading Enterprise (Sắp Renew)

**Tình huống:**
- Hợp đồng ATS hết hạn ngày **01/07/2026** — chỉ còn **13 ngày**.
- Health Score hiện tại: 8/10 — khả quan nhưng chưa chốt.
- Khách hàng đã gửi email hỏi về: (a) chi phí gia hạn, (b) tính năng mới, (c) hỗ trợ ưu tiên.
- Điểm yếu: Trong tháng có 1 lần downtime ngắn (2 giờ) do bảo trì — khách không hài lòng.
- Điểm mạnh: Performance ATS đã giúp khách tăng 15% lợi nhuận giao dịch so với manual.
- Giá trị hợp đồng hiện tại: 180.000.000 VND/năm.
- Upsell opportunity: Gói ATS Enterprise (350.000.000 VND/năm) với tính năng multi-account và AI signal.

**Retention Plan mẫu:**

```yaml
retention_plan:
  customer: "SME Trading Enterprise"
  priority: "CAO — Renew trong 13 ngày"
  actions:
    - action: "Gửi báo cáo custom ROI report"
      deadline: "20/06/2026"
      detail: "Tổng hợp số liệu: +15% lợi nhuận, 22 ngày uptime, 85% hệ thống ổn định"
    - action: "Demo tính năng mới ATS 2.0"
      deadline: "22/06/2026"
      detail: "Mời khách xem trước bản update ATS 2.0 với AI optimization"
    - action: "Gửi đề xuất renewal + upsell"
      deadline: "23/06/2026"
      detail: "Offer: Renew ATS Pro 180tr + tặng 2 tháng miễn phí nếu ký trước 25/06"
    - action: "Giảm giá upsell Enterprise"
      deadline: "25/06/2026"
      detail: "Ưu đãi đặc biệt: Enterprise 350tr -> 280tr (giảm 20%) nếu nâng cấp trong đợt renew"
    - action: "Follow-up call & chốt hợp đồng"
      deadline: "28/06/2026"
      detail: "CSM gọi điện xác nhận, xử lý objections nếu có"
  fallback:
    - "Nếu khách từ chối upsell: giữ nguyên gói Pro với discount 10% (162tr/năm)"
    - "Nếu khách do dự: offer gia hạn 3 tháng (45tr) để mở rộng thời gian cân nhắc"
```

**Expected output cho NguyenNga:**
> ✅ Xác định chính xác: Renewal sắp đến hạn, mức độ ưu tiên CAO.
> ✅ Đề xuất retention plan chi tiết: timeline, action items, upsell strategy, fallback options.
> ✅ Phân tích điểm mạnh (ROI +15%) để làm đòn bẩy thương lượng.
> ✅ Chuẩn bị kịch bản xử lý objection về downtime 2 giờ.
> ✅ Đánh giá upsell potential: Nếu thành công, tăng ARR từ 180tr lên 350tr (tăng 94%).

---

## 5. Tổng hợp đánh giá cho NguyenNga

| Tiêu chí | Mô tả | Điểm tối đa |
|---|---|---|
| **Phân tích hồ sơ KH** | Xác định đúng ngành, gói, ngày onboard, health score, tickets, usage | 2.0 |
| **Tracking Health Score** | Đọc và phân tích xu hướng 5 data points / KH | 2.0 |
| **Phát hiện Churn Signal** | Nhận diện signal, đánh giá mức độ nghiêm trọng, đề xuất action | 3.0 |
| **Xây dựng Retention Plan** | Timeline, action cụ thể, upsell, fallback | 2.0 |
| **Kỹ năng giao tiếp** | Trình bày clear, tiếng Việt chuyên nghiệp, lập luận logic | 1.0 |
| **Tổng** | | **10.0** |

---
*Dataset giả lập — Chỉ dành cho mục đích đánh giá nội bộ GĐ6.*
*Ngày tạo: 18/06/2026*
