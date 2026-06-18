# SKILL: activation

## Metadata

```yaml
name: activation
description: "Quy trình kích hoạt khách hàng mới: giúp khách đạt First Value nhanh nhất, đo lường activation milestone, can thiệp khi chậm kích hoạt"
version: 1.0.0-dev
agent: NguyenNga
category: CS
tools:
  - espocrm
inputs:
  - customer_data
  - onboarding_stage
  - product
outputs:
  - activation_plan
  - milestone_tracker
  - intervention_triggers
attribution: "Dựa trên citizenjosh/customer-success-skills"
```

---

## 1. Activation là gì?

Activation là thời điểm khách hàng nhận được **giá trị thực đầu tiên** từ sản phẩm — **không phải** chỉ đăng ký tài khoản hay ký hợp đồng.

- **Đăng ký / Sign-up** ≠ Activation. Đăng ký chỉ là bước vào cửa.
- **First Value** = lần đầu khách hàng trải nghiệm được lợi ích cốt lõi mà sản phẩm hứa hẹn.
- Mục tiêu của skill này: **rút ngắn thời gian từ sign-up → first value** xuống mức thấp nhất có thể.

Khi khách đạt activation, tỷ lệ giữ chân (retention) tăng gấp 3–5 lần so với khách chưa activation. Đây là chỉ số dẫn dắt (leading indicator) quan trọng nhất của Customer Success.

---

## 2. Activation Milestone theo sản phẩm

Mỗi sản phẩm có một chuỗi milestone riêng. Agent cần xác định đúng sản phẩm của khách và track theo lộ trình tương ứng.

### 2.1. MQL5 (Tự động giao dịch & MetaTrader)

| # | Milestone | Mô tả | Trạng thái |
|---|-----------|-------|------------|
| 1 | Cài đặt MT5 + MetaEditor | Khách tải và cài đặt thành công MetaTrader 5 kèm MetaEditor IDE | ☐ |
| 2 | Chạy EA template đầu tiên | Khách mở template Expert Advisor, compile không lỗi, chạy thử trên demo | ☐ |
| 3 | Hiểu code cơ bản | Khách đọc được cấu trúc EA, biết sửa tham số đầu vào, hiểu OnInit/OnTick/OnDeinit | ☐ |

**Dấu hiệu activation MQL5:** Khách tự tin mở MetaEditor, sửa được một tham số và chạy lại EA trên demo.

### 2.2. OPC (Operations & Process Control — Nền tảng quản lý vận hành)

| # | Milestone | Mô tả | Trạng thái |
|---|-----------|-------|------------|
| 1 | Login vào workspace | Khách đăng nhập lần đầu vào workspace được cấp, thấy được dashboard | ☐ |
| 2 | Tool setup | Khách cấu hình tool/agent đầu tiên: kết nối dữ liệu, thiết lập quyền, tạo channel | ☐ |
| 3 | Task đầu tiên | Khách tạo và giao task đầu tiên trong workspace | ☐ |
| 4 | Output đầu tiên | Khách nhận được kết quả hoặc báo cáo đầu tiên từ hệ thống | ☐ |

**Dấu hiệu activation OPC:** Khách nhìn thấy output thực tế từ workspace của mình (báo cáo, kết quả xử lý, alert).

### 2.3. Custom Bot (Chatbot tùy chỉnh)

| # | Milestone | Mô tả | Trạng thái |
|---|-----------|-------|------------|
| 1 | Kickoff call | Agent tổ chức cuộc họp kickoff với khách, thống nhất mục tiêu và phạm vi | ☐ |
| 2 | Spec confirmed | Khách review và xác nhận specification: luồng hội thoại, kịch bản, tích hợp | ☐ |
| 3 | First prototype chạy | Bản prototype đầu tiên được deploy, khách test và thấy bot phản hồi | ☐ |

**Dấu hiệu activation Custom Bot:** Khách chat thử với prototype và nhận được phản hồi đúng kỳ vọng lần đầu tiên.

---

## 3. Thời gian Activation Target

Mỗi sản phẩm có khung thời gian mục tiêu để đạt activation:

| Sản phẩm | Target (ngày) | Ghi chú |
|----------|---------------|---------|
| MQL5 | **7 ngày** | Sản phẩm kỹ thuật, cần đưa khách vào trạng thái "có thể tự code/sửa EA" nhanh |
| OPC | **14 ngày** | Quy trình nhiều bước, cần thời gian setup và training |
| Custom Bot | **7 ngày** | Phụ thuộc nhiều vào sự phối hợp của khách trong kickoff và spec |

**Nguyên tắc:** Đây là mốc cứng (hard target). Nếu quá thời gian này, nguy cơ khách rời bỏ (churn) tăng vọt.

---

## 4. Activation Score

**Activation Score** là thước đo % milestone hoàn thành trong timeframe quy định.

### Công thức

```
Activation Score = (Số milestone hoàn thành trong timeframe / Tổng số milestone) × 100%
```

### Ví dụ

- **MQL5 (7 ngày):** Khách hoàn thành 2/3 milestone → Score = 67% ✅
- **OPC (14 ngày):** Khách hoàn thành 1/4 milestone → Score = 25% ❌
- **Custom Bot (7 ngày):** Khách hoàn thành 3/3 milestone → Score = 100% 🎉

### Phân loại

| Score | Mức | Hành động |
|-------|-----|-----------|
| 100% | Hoàn thành | Chúc mừng, chuyển sang giai đoạn Adoption (customer-health-scoring) |
| 70–99% | Gần đạt | Gửi tài liệu hướng dẫn bổ sung, đặt lịch hỗ trợ ngắn |
| 50–69% | Trung bình | Kiểm tra rào cản, can thiệp nhẹ (email/tin nhắn hỗ trợ) |
| <50% | **Nguy cấp** | **Kích hoạt early warning — can thiệp ngay** |

---

## 5. Early Warning — Cảnh báo sớm

### Ngưỡng cảnh báo

- **Thời điểm check:** Ngày thứ **5** kể từ ngày bắt đầu onboarding
- **Ngưỡng:** Nếu Activation Score < **50%**
- **Hành động bắt buộc:** Gọi điện check-in trực tiếp với khách hàng (không chỉ email)

### Quy trình Early Warning

```
B1. Phát hiện: Hệ thống (espocrm) tự động tính Activation Score ngày 5
B2. Đánh cờ: Nếu <50% → activation_trigger = "early_warning"
B3. Gọi điện: Agent gọi cho khách trong vòng 24h
B4. Chẩn đoán: Xác định nguyên nhân chậm
    - Khách không biết bắt đầu từ đâu? → Gửi quickstart + demo 1:1
    - Khách gặp lỗi kỹ thuật? → Chuyển support team
    - Khách mất động lực? → Share case study, value story
    - Khách quá bận? → Đặt lịch step-by-step, chia nhỏ milestone
B5. Lập lại cam kết: Set lại timeline mới (max +7 ngày)
B6. Theo dõi: Check-in lại sau 3 ngày
```

### Nội dung cuộc gọi check-in (template)

```
Xin chào [Tên khách hàng],

Em từ team Customer Success — NguyenNga đây ạ.

Em thấy anh/chị đã bắt đầu dùng [sản phẩm] được 5 ngày rồi.
Em muốn gọi hỏi thăm xem mọi thứ có ổn không,
có chỗ nào anh/chị cần hỗ trợ thêm không ạ?

Em có thể giúp anh/chị:
- Hướng dẫn nhanh bước đầu tiên (5 phút)
- Kết nối với team kỹ thuật nếu gặp lỗi
- Điều chỉnh lộ trình cho phù hợp hơn

Anh/chị có 5–10 phút để nói chuyện không ạ?
```

---

## 6. Checklist cho Agent

Trước khi bắt đầu activation cho bất kỳ khách hàng nào, agent cần kiểm tra:

### 6.1. Đã có Activation Plan chưa?
- [ ] Xác định sản phẩm khách đang dùng (MQL5 / OPC / Custom Bot)
- [ ] Tạo activation plan trong espocrm với các milestone tương ứng
- [ ] Gán target date dựa trên loại sản phẩm
- [ ] Gửi plan cho khách để khách biết lộ trình

### 6.2. Đã track Milestone chưa?
- [ ] Nhập milestone list vào milestone_tracker
- [ ] Thiết lập trạng thái ban đầu (0/3 hoặc 0/4)
- [ ] Cập nhật sau mỗi tương tác với khách
- [ ] Đặt nhắc nhở (reminder) vào ngày 3, ngày 5, ngày 7

### 6.3. Có Trigger nếu chậm không?
- [ ] Kích hoạt early warning rule trong espocrm
- [ ] Ngưỡng: <50% ngày 5
- [ ] Tự động gửi thông báo cho agent
- [ ] Kênh liên lạc dự phòng (SMS/Zalo backup nếu không gọi được)

### 6.4. Checklist cuối
- [ ] Activation plan: ☐ OK / ☐ Chưa
- [ ] Milestone tracker: ☐ OK / ☐ Chưa
- [ ] Intervention trigger: ☐ OK / ☐ Chưa

---

## 7. Tích hợp với các skill khác

### Input: Từ customer-onboarding

Skill `customer-onboarding` cung cấp dữ liệu đầu vào cho activation:

| Trường | Nguồn | Mô tả |
|--------|-------|-------|
| `customer_data` | customer-onboarding | Thông tin khách hàng: tên, công ty, ngành, quy mô |
| `onboarding_stage` | customer-onboarding | Giai đoạn hiện tại: welcome_done / setup_done / training_done |
| `product` | customer-onboarding | Sản phẩm khách đăng ký: MQL5 / OPC / Custom Bot |

**Luồng dữ liệu:**

```
customer-onboarding
    → customer_data (tên, contact, product)
    → onboarding_stage (khách đã welcome chưa, đã setup chưa)
    ↓
[activation — SKILL NÀY]
    → Xác định activation milestone
    → Track tiến độ
    → Tính score
    → Phát hiện sớm nếu chậm
    ↓
customer-health-scoring
```

### Output: Cho customer-health-scoring

Skill này xuất dữ liệu cho `customer-health-scoring`:

| Trường | Mô tả | Định dạng |
|--------|-------|-----------|
| `activation_plan` | Kế hoạch activation đã tạo | JSON (milestones, target_dates) |
| `milestone_tracker` | Trạng thái từng milestone | JSON (milestone_id, status, completed_at) |
| `intervention_triggers` | Cảnh báo nếu có | JSON (trigger_type, severity, action) |

**Các trường health-score bị ảnh hưởng:**
- `activation_completed` (boolean) — khách đã activation chưa
- `activation_score` (0–100) — điểm activation
- `days_to_activation` (số ngày) — thời gian thực tế để đạt activation
- `early_warning_triggered` (boolean) — có bị cảnh báo sớm không
- `intervention_count` (số lần) — đã can thiệp bao nhiêu lần

---

## 8. Quy trình vận hành chi tiết

### 8.1. Khởi tạo (Ngày 0–1)

1. Agent nhận khách từ `customer-onboarding`
2. Xác định sản phẩm khách dùng
3. Tạo activation plan trong espocrm
4. Gửi email chào mừng + lộ trình activation cho khách
5. Đặt reminder ngày 3, ngày 5, ngày 7(14)

### 8.2. Theo dõi (Ngày 1–7/14)

1. Hàng ngày: kiểm tra milestone_tracker
2. Mỗi khi khách hoàn thành milestone → cập nhật ngay
3. Nếu khách chủ động liên hệ → ghi nhận và cập nhật trạng thái
4. Ngày 3: gửi email nhắc nhẹ nhàng, hỏi có cần hỗ trợ không

### 8.3. Đánh giá (Ngày 5)

1. Hệ thống tự động tính Activation Score
2. Nếu <50% → kích hoạt early warning
3. Agent gọi điện check-in trong 24h
4. Ghi nhận kết quả cuộc gọi vào espocrm

### 8.4. Kết thúc (Ngày 7/14)

1. Đánh giá Activation Score cuối kỳ
2. Nếu ≥ 70% → activation thành công, bàn giao cho `customer-health-scoring`
3. Nếu < 70% → gia hạn thêm 7 ngày, tăng cường hỗ trợ
4. Xuất dữ liệu: `activation_plan`, `milestone_tracker`, `intervention_triggers`

---

## 9. Cấu hình EspoCRM (tools)

### Entity cần có

| Entity | Mục đích |
|--------|----------|
| `ActivationPlan` | Lưu kế hoạch activation cho từng khách |
| `Milestone` | Lưu từng milestone, trạng thái, ngày hoàn thành |
| `ActivationScore` | Lưu điểm số theo thời điểm đánh giá |
| `InterventionLog` | Lưu lịch sử can thiệp |

### Workflow tự động

1. **Tạo ActivationPlan** khi khách đạt stage `onboarding_complete`
2. **Tính ActivationScore** tự động ngày 5 và ngày 7/14
3. **Gửi notification** cho agent khi score < 50%
4. **Tạo InterventionLog** khi agent thực hiện cuộc gọi check-in
5. **Đóng ActivationPlan** khi đạt 100% hoặc quá 14+7 ngày

### Dashboard / Báo cáo

- Số khách đang trong giai đoạn activation
- Activation Score trung bình theo sản phẩm
- Tỷ lệ kích hoạt early warning
- Thời gian activation trung bình (days)
- Top blockers (lý do chậm phổ biến)

---

## 10. Case study mẫu

### Case 1: Khách MQL5 activation nhanh (2 ngày)

- **Khách:** Anh Tuấn, trader cá nhân, đã biết MT4
- **Hành động:** Agent gửi video hướng dẫn cài MT5 + MetaEditor, tặng EA template mẫu
- **Kết quả:** Ngày 1: cài MT5 + chạy EA template. Ngày 2: đọc hiểu code cơ bản, tự sửa tham số
- **Activation Score:** 100% sau 2 ngày ✅
- **Bài học:** Khách có sẵn nền tảng → đẩy nhanh bằng template có sẵn

### Case 2: Khách OPC chậm activation (cần can thiệp)

- **Khách:** Chị Mai, quản lý vận hành, lần đầu dùng công cụ
- **Vấn đề:** Ngày 5 chỉ mới login, chưa setup tool → Score = 25%
- **Early warning:** Agent gọi điện, phát hiện chị không biết bắt đầu từ đâu
- **Can thiệp:** Agent hướng dẫn step-by-step qua screen share 30 phút
- **Kết quả:** Ngày 10: hoàn thành cả 4 milestone → Score 100%
- **Bài học:** Khách mới cần hướng dẫn tận tay, không thể tự learning

### Case 3: Khách Custom Bot spec kéo dài

- **Khách:** Công ty TNHH ABC, cần bot CSKH
- **Vấn đề:** Kickoff call xong, spec kéo dài 5 ngày vì nội bộ khách chưa thống nhất
- **Early warning:** Score = 33% ngày 5
- **Hành động:** Agent đề xuất dùng spec mẫu, khách chỉ cần điền thông tin
- **Kết quả:** Prototype chạy ngày 7, activation thành công
- **Bài học:** Cung cấp template/quick-start để giảm thời ra quyết định

---

## 11. Các lỗi thường gặp & cách xử lý

| Lỗi | Nguyên nhân | Giải pháp |
|-----|-------------|-----------|
| Khách không cài được MT5 | Firewall công ty, phiên bản Windows cũ | Hỗ trợ remote install, kiểm tra hệ thống |
| Khách chưa login workspace | Quên mật khẩu, chưa nhận được email invite | Resend invite, hướng dẫn reset password |
| Khách không hiểu spec | Spec quá kỹ thuật, thiếu hình ảnh minh họa | Tổ chức call review spec, dùng wireframe |
| Khách mất liên lạc | Bận, ưu tiên thấp | Gửi email + SMS + gọi lại sau 48h |
| Khách không thấy giá trị | Chưa hiểu use case phù hợp | Chia sẻ case study cùng ngành, demo customized |

---

## 12. Các chỉ số KPI cho skill

| KPI | Mục tiêu | Cách đo |
|-----|----------|---------|
| Tỷ lệ activation thành công | ≥ 80% | % khách đạt ≥ 70% Activation Score trong target timeframe |
| Thời gian activation trung bình | ≤ target days | Trung bình số ngày từ start → activation completed |
| Tỷ lệ early warning | ≤ 30% | % khách bị kích hoạt early warning |
| Tỷ lệ phục hồi sau early warning | ≥ 60% | % khách đạt activation sau can thiệp |
| Thời gian phản hồi early warning | ≤ 24h | Thời gian từ trigger → agent gọi điện |

---

## 13. Tài liệu tham khảo

- [citizenjosh/customer-success-skills](https://github.com/citizenjosh/customer-success-skills) — Bộ skill gốc
- [customer-onboarding](skills/analytics-cs/customer-onboarding/SKILL.md) — Skill đầu vào
- [customer-health-scoring](skills/analytics-cs/customer-health-scoring/SKILL.md) — Skill đầu ra
- EspoCRM Documentation — Cấu hình workflow & automation
- "Customer Success: How Innovative Companies Are Reducing Churn" — Nick Mehta

---

## Changelog

| Phiên bản | Ngày | Tác giả | Thay đổi |
|-----------|------|---------|----------|
| 1.0.0-dev | 2026-06-18 | NguyenNga | Khởi tạo, customize từ citizenjosh/customer-success-skills |

---

*Skill này được tùy chỉnh bởi NguyenNga cho đội ngũ Customer Success — Linh An, Phòng Marketing & Sales, GD4.*
