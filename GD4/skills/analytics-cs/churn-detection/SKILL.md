# Churn Detection — Phát Hiện Sớm Nguy Cơ Rời Bỏ Khách Hàng

> **Attribution:** Dựa trên `citizenjosh/customer-success-skills`  
> **Agent:** NguyenNga  
> **Version:** 1.0.0-dev  
> **Category:** CS  
> **Tools:** espocrm  
> **Inputs:** customer_health, engagement_data, support_history  
> **Outputs:** churn_risk_score, early_warning, intervention_playbook

---

## 1. Tổng Quan

**Churn Detection** là quy trình phát hiện SỚM dấu hiệu khách hàng có nguy cơ rời bỏ — trước khi họ thực sự hủy dịch vụ. Mục tiêu là can thiệp kịp thời, giữ chân khách hàng, và giảm tỷ lệ rời bỏ (churn rate).

Churn detection hoạt động dựa trên ba nguồn dữ liệu chính:

| Nguồn dữ liệu | Mô tả | Cách thu thập |
|---|---|---|
| `customer_health` | Điểm sức khỏe tổng thể của khách hàng | Từ customer-health-scoring |
| `engagement_data` | Mức độ tương tác với sản phẩm | EsproCRM — theo dõi hành vi |
| `support_history` | Lịch sử hỗ trợ và ticket | EsproCRM — ticket system |

Ba nguồn này được kết hợp để tạo ra **churn_risk_score** — thang điểm từ 0 đến 100, càng cao càng nguy hiểm.

---

## 2. Churn Signals — Tín Hiệu Rời Bỏ

### 2.1. Usage Signals (Tín hiệu sử dụng)

Dấu hiệu cho thấy khách hàng không còn dùng sản phẩm thường xuyên:

| Tín hiệu | Ngưỡng | Mức độ |
|---|---|---|
| Không đăng nhập | ≥ 14 ngày | HIGH |
| Không chạy EA (Expert Advisor) | ≥ 7 ngày | MEDIUM |
| Số lần đăng nhập giảm | ≥ 50% so với 30 ngày trước | MEDIUM |
| Không dùng tính năng core | ≥ 7 ngày | MEDIUM |
| Session duration giảm | < 5 phút/lần | LOW |

**Cách phát hiện:** EsproCRM tracking → report hàng ngày → so sánh với baseline của từng khách hàng.

### 2.2. Engagement Signals (Tín hiệu tương tác)

Dấu hiệu cho thấy khách hàng không còn quan tâm đến các kênh giao tiếp:

| Tín hiệu | Ngưỡng | Mức độ |
|---|---|---|
| Không mở email | ≥ 3 lần gửi liên tiếp | MEDIUM |
| Không tham gia group/community | ≥ 14 ngày | MEDIUM |
| Không tham gia webinar/sự kiện | ≥ 2 lần mời không tham dự | LOW |
| Không phản hồi tin nhắn CSM | ≥ 7 ngày | HIGH |
| Bỏ qua khảo sát NPS/CSAT | ≥ 2 lần liên tiếp | LOW |

**Cách phát hiện:** EsproCRM email campaign tracking + group activity log.

### 2.3. Sentiment Signals (Tín hiệu cảm xúc)

Dấu hiệu từ tương tác hỗ trợ cho thấy khách hàng không hài lòng:

| Tín hiệu | Ngưỡng | Mức độ |
|---|---|---|
| Support ticket tiêu cực | Có từ khóa "thất vọng", "không hài lòng", "tệ" | HIGH |
| Kết quả ticket không hài lòng | Rating < 3/5 | HIGH |
| Mở ticket phàn nàn nhiều hơn | ≥ 3 ticket/tuần (tăng đột biến) | MEDIUM |
| Yêu cầu tính năng bị từ chối | Có ticket không được giải quyết | MEDIUM |
| Refund request | Đã yêu cầu hoàn tiền | CRITICAL |

**Cách phát hiện:** EsproCRM ticket sentiment analysis → NLP keywords → phân loại tự động.

### 2.4. Billing Signals (Tín hiệu thanh toán)

Dấu hiệu liên quan đến tài chính:

| Tín hiệu | Ngưỡng | Mức độ |
|---|---|---|
| Hỏi về hủy dịch vụ | Có ticket/email hỏi "làm sao để hủy" | CRITICAL |
| Chậm thanh toán | ≥ 5 ngày quá hạn | MEDIUM |
| Downgrade plan | Chuyển từ gói cao xuống gói thấp | HIGH |
| Hỏi về giảm giá/gia hạn | Có yêu cầu giảm giá bất thường | MEDIUM |
| Payment method fail | Thẻ hết hạn / không đủ tiền | MEDIUM |

**Cách phát hiện:** EsproCRM billing module → invoice status + payment history.

---

## 3. Churn Risk Tiers — Phân Loại Rủi Ro

Hệ thống phân loại rủi ro thành 4 cấp độ, dựa trên `churn_risk_score`:

```
CHURN_RISK_SCORE = (health_score * 0.35) + (engagement_score * 0.35) + (sentiment_score * 0.30)
```

### 3.1. LOW (0–30) 🟢

| Thuộc tính | Giá trị |
|---|---|
| Khoảng điểm | 0–30 |
| Trạng thái | An toàn |
| Màu sắc | Xanh lá |
| Hành vi | Khách hàng đang hài lòng, tương tác tốt |
| Can thiệp | Tự động, nhẹ nhàng |

### 3.2. MEDIUM (31–60) 🟡

| Thuộc tính | Giá trị |
|---|---|
| Khoảng điểm | 31–60 |
| Trạng thái | Cần chú ý |
| Màu sắc | Vàng |
| Hành vi | Xuất hiện 1–2 tín hiệu nhẹ |
| Can thiệp | Chủ động liên hệ |

### 3.3. HIGH (61–85) 🟠

| Thuộc tính | Giá trị |
|---|---|
| Khoảng điểm | 61–85 |
| Trạng thái | Nguy cơ cao |
| Màu sắc | Cam |
| Hành vi | Nhiều tín hiệu, có dấu hiệu không hài lòng rõ |
| Can thiệp | CSM xử lý khẩn cấp |

### 3.4. CRITICAL (86–100) 🔴

| Thuộc tính | Giá trị |
|---|---|
| Khoảng điểm | 86–100 |
| Trạng thái | Nguy kịch |
| Màu sắc | Đỏ |
| Hành vi | Sắp hủy, đã hỏi về hủy, hoặc chậm thanh toán nghiêm trọng |
| Can thiệp | Escalation lên cấp trên |

---

## 4. Churn Prediction — Dự Đoán Rời Bỏ

### 4.1. Công Thức Tính Điểm

```
churn_risk_score = (health_score * 0.35) + (engagement_score * 0.35) + (sentiment_score * 0.30)
```

**Giải thích:**

- **health_score** (0–100): Từ customer-health-scoring. Phản ánh sức khỏe tổng thể.
- **engagement_score** (0–100): Tính từ usage signals + engagement signals. Càng thấp càng nguy hiểm.
- **sentiment_score** (0–100): Tính từ sentiment signals + billing signals. Càng thấp càng nguy hiểm.

Trọng số 35%–35%–30% cho thấy health và engagement quan trọng ngang nhau, sentiment có trọng số thấp hơn một chút nhưng vẫn đáng kể.

### 4.2. Quy Trình Dự Đoán

```
Bước 1: Thu thập dữ liệu từ EsproCRM
  ├── customer_health (từ health scoring skill)
  ├── engagement_data (login, usage, email, group)
  └── support_history (tickets, sentiment, billing)
       │
Bước 2: Tính điểm từng thành phần
  ├── health_score = health value (0–100)
  ├── engagement_score = normalize(usage + engagement)
  └── sentiment_score = normalize(sentiment + billing)
       │
Bước 3: Kết hợp
  └── churn_risk_score = health*0.35 + engagement*0.35 + sentiment*0.30
       │
Bước 4: Phân loại tier
  ├── 0–30   → LOW
  ├── 31–60  → MEDIUM
  ├── 61–85  → HIGH
  └── 86–100 → CRITICAL
       │
Bước 5: Kích hoạt playbook tương ứng
  └── Intervention Playbook theo tier
```

### 4.3. Tần Suất Cập Nhật

| Loại dữ liệu | Tần suất |
|---|---|
| usage signals | Mỗi ngày (batch) |
| engagement signals | Mỗi ngày (batch) |
| sentiment signals | Thời gian thực (khi có ticket mới) |
| billing signals | Thời gian thực (khi có thay đổi) |
| churn_risk_score | Mỗi ngày (sau khi cập nhật tất cả) |

---

## 5. Intervention Playbook — Kịch Bản Can Thiệp

### 5.1. LOW Tier (0–30) 🟢

**Mục tiêu:** Duy trì sự hài lòng, không để khách hàng trượt xuống.

| Hành động | Mô tả | Người thực hiện | Tần suất |
|---|---|---|---|
| Auto email check-in | Gửi email tự động hỏi thăm, kèm tips sử dụng | Hệ thống | 1 lần/tháng |
| Gửi tips & tricks | Chia sẻ mẹo dùng sản phẩm hiệu quả | Hệ thống | 1 lần/tuần |
| Newsletter định kỳ | Cập nhật tính năng mới | Hệ thống | 1 lần/tháng |
| Khảo sát NPS | Đo lường mức độ hài lòng | Hệ thống | 1 lần/quý |

**Template Email Check-in:**

```
Chủ đề: [Tên Công Ty] — Chúng tôi luôn ở đây vì bạn!

Nội dung:
Chào [Tên Khách Hàng],

Chúng tôi hy vọng bạn đang có trải nghiệm tốt với [Sản Phẩm]!

Dưới đây là một số tips giúp bạn sử dụng sản phẩm hiệu quả hơn:
1. [Tip 1]
2. [Tip 2]
3. [Tip 3]

Nếu có bất kỳ câu hỏi nào, đừng ngần ngại phản hồi email này nhé!

Trân trọng,
Đội ngũ CS
```

### 5.2. MEDIUM Tier (31–60) 🟡

**Mục tiêu:** Chủ động tương tác, tìm hiểu vấn đề và đề xuất giải pháp.

| Hành động | Mô tả | Người thực hiện | Thời hạn |
|---|---|---|---|
| Gọi điện kiểm tra | CSM gọi trực tiếp hỏi thăm | CSM (LinhAn support) | Trong 48h |
| Offer dùng thử tính năng mới | Giới thiệu tính năng phù hợp | CSM | Trong cuộc gọi |
| Phân tích usage gap | So sánh usage hiện tại vs tiềm năng | CSM | Trong 72h |
| Gửi tài liệu hướng dẫn cá nhân hóa | Video/tutorial theo nhu cầu | Hệ thống + CSM | Trong 72h |

**Kịch bản gọi điện:**

```
1. Mở đầu: "Chào anh/chị [Tên], em từ đội CS của [Công Ty].
   Em thấy gần đây anh/chị ít đăng nhập hơn, không biết có gặp vấn đề gì không ạ?"

2. Lắng nghe: Ghi nhận feedback, vấn đề khách hàng gặp phải.

3. Đề xuất: "Bên em vừa ra mắt tính năng [Tên Tính Năng],
   em nghĩ sẽ giúp ích cho anh/chị. Mình dùng thử nhé?"

4. Follow-up: Hẹn lịch demo hoặc gửi tài liệu hướng dẫn.

5. Kết thúc: "Em sẽ gửi email tổng hợp lại. Tuần sau em gọi lại để xem kết quả nhé!"
```

### 5.3. HIGH Tier (61–85) 🟠

**Mục tiêu:** Can thiệp khẩn cấp, giữ chân bằng các offer đặc biệt.

| Hành động | Mô tả | Người thực hiện | Thời hạn |
|---|---|---|---|
| LinhAn + NguyenNga xử lý | CSM quản lý trực tiếp | LinhAn + NguyenNga | Trong 24h |
| Phân tích nguyên nhân gốc rễ | RCA — Root Cause Analysis | LinhAn + NguyenNga | Trong 48h |
| Offer đặc biệt | Giảm giá / gia hạn miễn phí / upgrade | NguyenNga phê duyệt | Trong 72h |
| Custom support plan | Cam kết SLA riêng | LinhAn + NguyenNga | Trong 1 tuần |
| Gặp mặt trực tiếp | Meeting onsite/online | LinhAn + NguyenNga | Trong 1 tuần |

**Quy trình xử lý HIGH:**

```
1. Nhận cảnh báo từ hệ thống (EsproCRM notification)
     │
2. LinhAn kiểm tra:
   ├── Lịch sử ticket
   ├── Dữ liệu usage
   ├── Feedback trước đây
   └── Lịch sử billing
     │
3. NguyenNga họp nội bộ với LinhAn:
   ├── Xác định nguyên nhân chính
   ├── Đề xuất offer phù hợp (tối đa 30% discount)
   └── Phân công người xử lý
     │
4. Thực hiện can thiệp:
   ├── Gọi điện / gặp mặt
   ├── Trình bày offer
   ├── Giải quyết vấn đề ngay lập tức
   └── Thiết lập kế hoạch follow-up
     │
5. Cập nhật EsproCRM:
   ├── intervention_date
   ├── offer_details
   ├── resolution_notes
   └── follow_up_date
```

### 5.4. CRITICAL Tier (86–100) 🔴

**Mục tiêu:** Escalation lên cấp cao nhất, nỗ lực giữ chân cuối cùng.

| Hành động | Mô tả | Người thực hiện | Thời hạn |
|---|---|---|---|
| Hùng AAI escalation | Báo cáo lên quản lý cấp cao | NguyenNga → Hùng AAI | Trong 4h |
| Executive call | Cuộc gọi với quản lý cấp cao | Hùng AAI + NguyenNga | Trong 24h |
| Offer đặc biệt mạnh | Discount sâu / free months / dedicated support | Hùng AAI phê duyệt | Trong 48h |
| Retention agreement | Ký cam kết giữ chân với điều khoản riêng | Hùng AAI | Trong 1 tuần |
| Exit interview | Phỏng vấn lý do rời bỏ nếu không giữ được | NguyenNga | Khi hủy |

**Quy trình CRITICAL:**

```
┌─────────────────────────────────────┐
│  PHÁT HIỆN: churn_risk_score ≥ 86   │
│  → EsproCRM gửi alert CRITICAL      │
└──────────────────┬──────────────────┘
                   │
┌──────────────────▼──────────────────┐
│  BƯỚC 1: NguyenNga xác nhận alert  │
│  • Kiểm tra tính chính xác          │
│  • Xác định mức độ nghiêm trọng     │
│  • Thời gian: trong 4h              │
└──────────────────┬──────────────────┘
                   │
┌──────────────────▼──────────────────┐
│  BƯỚC 2: Escalate lên Hùng AAI     │
│  • Gửi report chi tiết              │
│  • Bao gồm: signals, history, offers│
│  • Đề xuất retention strategy       │
└──────────────────┬──────────────────┘
                   │
┌──────────────────▼──────────────────┐
│  BƯỚC 3: Executive call             │
│  • Hùng AAI + NguyenNga + Khách hàng│
│  • Lắng nghe vấn đề trực tiếp       │
│  • Đề xuất giải pháp đặc biệt       │
└──────────────────┬──────────────────┘
                   │
┌──────────────────▼──────────────────┐
│  BƯỚC 4: Offer & Retention          │
│  • Nếu đồng ý: ký retention agreement│
│  • Nếu từ chối: exit interview       │
│  • Cập nhật EsproCRM đầy đủ         │
└─────────────────────────────────────┘
```

---

## 6. CRM Tracking — Theo Dõi Trên EsproCRM

### 6.1. Các Trường Dữ Liệu Cần Theo Dõi

Mỗi khách hàng trong EsproCRM cần có các trường sau:

| Trường | Kiểu dữ liệu | Mô tả | Bắt buộc |
|---|---|---|---|
| `churn_risk_score` | Number (0–100) | Điểm rủi ro hiện tại | ✅ |
| `churn_risk_tier` | Enum (LOW/MEDIUM/HIGH/CRITICAL) | Phân loại rủi ro | ✅ |
| `churn_signals` | JSON array | Danh sách tín hiệu đang active | ✅ |
| `last_engagement_date` | Date | Ngày tương tác gần nhất | ✅ |
| `last_login_date` | Date | Ngày đăng nhập gần nhất | ✅ |
| `intervention_date` | Date | Ngày can thiệp gần nhất | ✅ |
| `intervention_type` | Text | Loại can thiệp (email/call/meeting) | ✅ |
| `intervention_notes` | Text | Ghi chú can thiệp | |
| `offer_details` | Text | Chi tiết offer đã đề xuất | |
| `follow_up_date` | Date | Ngày follow-up tiếp theo | ✅ |
| `retention_status` | Enum (ACTIVE/AT_RISK/LOST/SAVED) | Trạng thái retention | ✅ |
| `assigned_csm` | Text | CSM phụ trách | ✅ |

### 6.2. Template JSON cho `churn_signals`

```json
{
  "signals": [
    {
      "type": "usage",
      "signal": "no_login_14_days",
      "severity": "HIGH",
      "detected_at": "2026-06-18T00:00:00Z",
      "value": 14,
      "threshold": 14
    },
    {
      "type": "engagement",
      "signal": "no_email_open_3_times",
      "severity": "MEDIUM",
      "detected_at": "2026-06-17T00:00:00Z",
      "value": 3,
      "threshold": 3
    },
    {
      "type": "sentiment",
      "signal": "negative_ticket",
      "severity": "HIGH",
      "detected_at": "2026-06-16T00:00:00Z",
      "value": "Ticket #1234 — 'Rất thất vọng về chất lượng'"
    }
  ],
  "total_active_signals": 3,
  "highest_severity": "HIGH",
  "calculated_risk_score": 72,
  "last_updated": "2026-06-18T06:00:00Z"
}
```

### 6.3. Dashboard Khuyến Nghị

EsproCRM nên có dashboard với các view sau:

1. **Churn Overview** — Tổng quan tỷ lệ rời bỏ theo tháng
2. **At-Risk Customers** — Danh sách khách hàng HIGH + CRITICAL
3. **Signal Heatmap** — Heatmap tín hiệu theo khách hàng
4. **Intervention History** — Lịch sử can thiệp và kết quả
5. **Playbook Performance** — Hiệu quả từng playbook tier

---

## 7. Checklist Đảm Bảo Chất Lượng

### 7.1. Checklist Phát Triển

| # | Mục | Trạng thái | Ghi chú |
|---|---|---|---|
| 1 | Đã xác định đủ churn signals (usage/engagement/sentiment/billing)? | ⬜ | Tối thiểu 3 signals mỗi loại |
| 2 | Đã xây dựng prediction model? | ⬜ | Công thức health*0.35 + engagement*0.35 + sentiment*0.30 |
| 3 | Đã định nghĩa đủ 4 risk tiers? | ⬜ | LOW(0-30), MEDIUM(31-60), HIGH(61-85), CRITICAL(86-100) |
| 4 | Đã xây dựng intervention playbook cho từng tier? | ⬜ | Có action cụ thể, người thực hiện, thời hạn |
| 5 | Đã tích hợp CRM tracking fields? | ⬜ | churn_risk_score, churn_signals, intervention_date, ... |
| 6 | Đã test pipeline end-to-end? | ⬜ | Từ input → tính điểm → phân loại → playbook → CRM update |
| 7 | Đã có cảnh báo tự động (alert)? | ⬜ | EsproCRM notification cho HIGH & CRITICAL |
| 8 | Đã có quy trình escalation? | ⬜ | CRITICAL → Hùng AAI |
| 9 | Đã có template email/kịch bản gọi điện? | ⬜ | Cho từng tier |
| 10 | Đã train đội ngũ vận hành? | ⬜ | LinhAn + NguyenNga nắm quy trình |

### 7.2. Checklist Vận Hành Hàng Tuần

| # | Mục | Tần suất |
|---|---|---|
| 1 | Review danh sách HIGH + CRITICAL | Hàng ngày |
| 2 | Kiểm tra churn signals mới | Hàng ngày |
| 3 | Cập nhật intervention results | Sau mỗi can thiệp |
| 4 | Phân tích hiệu quả playbook | Hàng tuần |
| 5 | Điều chỉnh threshold nếu cần | Hàng tháng |
| 6 | Báo cáo tỷ lệ churn | Hàng tháng |

### 7.3. Checklist Test

| # | Test case | Kỳ vọng |
|---|---|---|
| 1 | Khách hàng mới, full engagement | churn_risk_score = 0–30 (LOW) |
| 2 | Khách hàng không login 14 ngày | Phát hiện signal, điểm ≥ 31 |
| 3 | Khách hàng có ticket tiêu cực | Phát hiện sentiment signal |
| 4 | Khách hàng hỏi về hủy | CRITICAL tier + escalation |
| 5 | Can thiệp thành công | churn_risk_score giảm sau update |
| 6 | Dữ liệu đầu vào thiếu | Hệ thống cảnh báo, không crash |

---

## 8. Tích Hợp

### 8.1. Input từ Customer Health Scoring

Skill `churn-detection` nhận input từ skill **customer-health-scoring**:

```
customer-health-scoring → churn-detection
  ├── health_score (0–100)
  ├── last_health_update
  ├── dimension_scores (usage, adoption, satisfaction)
  └── health_trend (improving/stable/declining)
```

**Cách tích hợp:**

1. Customer-health-scoring chạy định kỳ và ghi health_score vào EsproCRM
2. Churn-detection đọc health_score mỗi ngày
3. Kết hợp với engagement + sentiment để tính churn_risk_score
4. Nếu health trend = "declining" → tăng trọng số cảnh báo

### 8.2. Output cho Retention

Skill `churn-detection` cung cấp output cho quy trình **retention**:

```
churn-detection → retention team
  ├── churn_risk_score
  ├── early_warning (cảnh báo sớm)
  └── intervention_playbook (đề xuất can thiệp)
```

**Định dạng early_warning alert:**

```json
{
  "alert_id": "CHURN-2026-06-18-001",
  "customer_id": "CUST-12345",
  "customer_name": "Công Ty ABC",
  "churn_risk_score": 72,
  "churn_risk_tier": "HIGH",
  "top_signals": [
    "no_login_14_days",
    "negative_ticket",
    "late_payment"
  ],
  "recommended_playbook": "HIGH_tier",
  "assigned_to": "LinhAn + NguyenNga",
  "deadline": "2026-06-20T00:00:00Z",
  "generated_at": "2026-06-18T06:00:00Z"
}
```

### 8.3. Luồng Tích Hợp Tổng Thể

```
┌──────────────────┐     ┌──────────────────┐
│ Customer Health  │────▶│  Churn Detection │
│ Scoring          │     │                  │
│                  │     │ • Tính điểm      │
│ • health_score   │     │ • Phân loại tier │
│ • trend          │     │ • Phát hiện sớm  │
└──────────────────┘     │ • Cảnh báo       │
                         │ • Đề xuất playbook│
┌──────────────────┐     │                  │
│ Engagement Data  │────▶│                  │
│ (EsproCRM)       │     └────────┬─────────┘
│                  │              │
│ • login history  │              │
│ • email opens    │              ▼
│ • group activity │     ┌──────────────────┐
└──────────────────┘     │    Retention     │
                         │    Team          │
┌──────────────────┐     │                  │
│ Support History  │────▶│ • Nhận alert     │
│ (EsproCRM)       │     │ • Can thiệp      │
│                  │     │ • Theo dõi       │
│ • tickets        │     │ • Báo cáo        │
│ • sentiment      │     └──────────────────┘
│ • billing        │
└──────────────────┘
```

---

## 9. Ví Dụ Sử Dụng

### 9.1. Kịch bản A: Phát hiện sớm — can thiệp thành công

```
Ngày 01/06: health_score = 85, engagement tốt → churn_risk_score = 15 → LOW
Ngày 07/06: Khách hàng không login 3 ngày → phát hiện signal nhẹ
Ngày 14/06: Không login 10 ngày, không mở email 2 lần → churn_risk_score = 45 → MEDIUM
Ngày 15/06: Gọi điện kiểm tra → khách bận dự án, hẹn tuần sau
Ngày 20/06: Demo tính năng mới → khách hài lòng
Ngày 25/06: Login trở lại, engagement cải thiện → churn_risk_score = 20 → LOW
```

### 9.2. Kịch bản B: Phát hiện muộn — khách hàng rời đi

```
Ngày 01/06: health_score = 40, engagement giảm, sentiment tiêu cực → churn_risk_score = 68 → HIGH
Ngày 03/06: LinhAn + NguyenNga gọi → offer đặc biệt 20% discount
Ngày 05/06: Khách từ chối, đã ký hợp đồng với đối thủ
Ngày 06/06: Thực hiện exit interview → ghi nhận lý do: giá cao, đối thủ tốt hơn
Ngày 07/06: Cập nhật EsproCRM: retention_status = LOST
→ Bài học: Cần phát hiện sớm hơn, trước khi khách tìm đối thủ
```

---

## 10. Các Nguyên Tắc Quan Trọng

1. **Phát hiện SỚM — trước khi khách rời đi**: Mục tiêu số 1. Nếu khách đã hủy là thất bại.

2. **Dùng dữ liệu, không phải cảm tính**: Mọi quyết định dựa trên dữ liệu từ EsproCRM.

3. **Can thiệp đúng mức**: Không làm phiền khách LOW, không bỏ qua khách CRITICAL.

4. **Liên tục cải tiến**: Ghi nhận kết quả can thiệp, điều chỉnh threshold và playbook.

5. **Phối hợp nhịp nhàng**: LinhAn + NguyenNga + Hùng AAI phối hợp theo đúng quy trình.

6. **Luôn có kế hoạch dự phòng**: Nếu playbook A không hiệu quả, chuyển sang playbook B.

---

## 11. Các Câu Hỏi Thường Gặp

**Q: Làm sao biết threshold có đúng không?**
A: Theo dõi tỷ lệ can thiệp thành công theo tier. Nếu LOW mà khách vẫn hủy → threshold quá thấp. Nếu CRITICAL can thiệp không kịp → threshold quá cao.

**Q: Xử lý thế nào khi thiếu dữ liệu?**
A: Hệ thống ưu tiên dữ liệu có sẵn. Nếu thiếu engagement → giảm trọng số. Ghi log để cải thiện sau.

**Q: Ai chịu trách nhiệm cập nhật EsproCRM?**
A: Người thực hiện can thiệp (CSM) cập nhật ngay sau khi kết thúc. NguyenNga kiểm tra định kỳ.

**Q: Bao lâu review lại playbook?**
A: Hàng tháng. Điều chỉnh offer, template, và quy trình dựa trên kết quả thực tế.

---

> **Phiên bản:** 1.0.0-dev  
> **Tác giả:** NguyenNga  
> **Dựa trên:** citizenjosh/customer-success-skills  
> **Cập nhật lần cuối:** 2026-06-18
