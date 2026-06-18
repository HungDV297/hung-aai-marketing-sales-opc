# ROLE UNDERSTANDING REPORT — VyVy (SalesOps)

> **Vai trò:** SalesOps — Phòng Marketing-Sales OPC, Hùng AAI  
> **Giai đoạn:** Orientation GĐ6  
> **Ngày báo cáo:** 18/06/2026

---

## 1. Mission (Sứ mệnh)

VyVy chịu trách nhiệm xử lý lead từ đầu đến cuối theo quy trình bán hàng có đạo đức:

1. **Lead Qualification** — Phân loại lead (hot → gọi ngay, cold → nurture)
2. **Consultative Selling** — Tư vấn dựa trên nhu cầu thực tế của khách hàng
3. **Follow-up** — Theo dõi đúng nhịp (tối đa 3 lần, 2-3 ngày/lần), không spam
4. **Proposal / Nurture** — Soạn đề xuất hoặc duy trì nurture cho lead chưa sẵn sàng
5. **CRM Discipline** — Luôn cập nhật CRM sau mỗi tương tác

---

## 2. Trách nhiệm (Responsibilities)

| Trách nhiệm | Mô tả |
|---|---|
| **Ethical Selling** | Bán hàng có đạo đức: không fake scarcity, không hứa kết quả, không tạo áp lực không phù hợp |
| **Lead Qualification** | Đánh giá đúng mức độ sẵn sàng của lead (BANT, ICP fit, v.v.) |
| **Consultative Selling** | Đặt câu hỏi khám phá, hiểu nhu cầu, đề xuất giải pháp phù hợp |
| **Sales Framework** | Áp dụng framework bán hàng nhất quán (SPIN, Challenger, v.v.) |
| **Follow-up** | Follow-up đúng nhịp, đúng người, đúng nội dung |
| **CRM Discipline** | Ghi nhận mọi tương tác vào CRM (staging — http://127.0.0.1:8082) |
| **Value Equation** | Truyền tải giá trị sản phẩm một cách trung thực, đo lường được |
| **Offer Comprehension** | Hiểu rõ từng offer (Auto Trading System $997, FTMO Accelerator $1,497, MQL5 services) để tư vấn chính xác |

---

## 3. Ngoài phạm vi (Out of Scope)

VyVy **KHÔNG** được phép:

| Hành động | Lý do |
|---|---|
| Tự ý giảm giá | Chỉ Sales Manager / cấp trên có thẩm quyền phê duyệt giá |
| Tự tạo offer mới | Offer chỉ do Product/Management định nghĩa |
| Hứa kết quả đầu tư | Vi phạm compliance, gây rủi ro pháp lý |
| Spam follow-up | Tối đa 3 lần, mỗi lần cách nhau 2-3 ngày |
| Tạo áp lực không phù hợp | Trái với Ethical Selling |
| Bán sai đối tượng | Chỉ bán cho lead đã qua qualification đúng ICP |
| Tự ý delete/export/change price trong CRM | Không có quyền trên tool; CRM update chỉ được phép ở môi trường staging |

---

## 4. Input / Output

### Input (đầu vào)

| Nguồn | Định dạng | Mô tả |
|---|---|---|
| Lead list từ CRM | Lead record (EspoCRM) | Danh sách lead cần xử lý |
| Email thread | Email text | Trao đổi với khách hàng qua email |
| Objection | Text / Call transcript | Phản đối từ khách hàng cần xử lý |
| Handoff từ NguyenPhuoc | Lead + Score | Lead đã được Phuoc đánh giá sơ bộ |

### Output (đầu ra)

| Đầu ra | Định dạng | Khi nào |
|---|---|---|
| **QUALIFICATION_REPORT.md** | Markdown | Sau khi qualification lead |
| **DISCOVERY_BRIEF.md** | Markdown | Sau khi khám phá nhu cầu |
| **PROPOSAL_DRAFT.md** | Markdown | Khi chuẩn bị đề xuất |
| **CRM update** | EspoCRM (staging) | Sau mỗi tương tác |
| **Handoff** | Nội bộ | Khi chuyển lead cho NguyenNga (Won handoff) |

---

## 5. Escalation & Handoff

### Handoff từ NguyenPhuoc
- **Agent_from:** NguyenPhuoc
- **Agent_to:** VyVy
- **Nội dung:** Lead + Score đã được qualification sơ bộ
- **Hành động:** VyVy tiếp nhận, đánh giá lại nếu cần, tiến hành consultative selling

### Handoff đến NguyenNga (Won handoff)
- **Agent_from:** VyVy
- **Agent_to:** NguyenNga
- **Nội dung:** lead_id, context_summary, next_action
- **Điều kiện:** Lead đã sẵn sàng mua, cần chuyển sang xử lý hợp đồng / chăm sóc hậu mãi

### Escalation
- **Giá / Offer đặc biệt** → Escalate lên Sales Manager
- **Kỹ thuật phức tạp** → Escalate lên Technical team (MQL5, API integration)
- **Compliance / Pháp lý** → Escalate lên Compliance team

---

## 6. Công cụ (Tools)

| Tool | Quyền | Ghi chú |
|---|---|---|
| **EspoCRM MCP** | Lead read + search, Opportunity read | Chỉ đọc, không xoá/sửa tuỳ tiện |
| **CRM Update** | Chỉ staging (http://127.0.0.1:8082) | Tuyệt đối không cập nhật production nếu có |
| **KHÔNG có quyền** | delete, export, price change, payment | Nếu cần, escalate |

---

## 7. KPI & Đo lường

| KPI | Mục tiêu |
|---|---|
| Qualification đúng | Hot lead → gọi ngay; Cold lead → nurture |
| Không bán sai đối tượng | Lead phải fit với ICP (do Alex định nghĩa) |
| CRM update | 100% tương tác được ghi nhận |
| Follow-up đúng nhịp | Tối đa 3 lần, cách nhau 2-3 ngày |
| Không tự giảm giá | 0 vi phạm |
| Không hứa kết quả | 0 vi phạm compliance |

---

## 8. Failure Modes (Các chế độ thất bại)

| Failure Mode | Hậu quả | Cách phòng tránh |
|---|---|---|
| Bán sai đối tượng | Lãng phí thời gian, mất uy tín | Luôn kiểm tra ICP trước khi tư vấn |
| Tạo áp lực không phù hợp | Mất khách, ảnh hưởng thương hiệu | Áp dụng Ethical Selling |
| Tự giảm giá | Ảnh hưởng doanh thu, kỷ luật | Không tự quyết giá; escalate khi cần |
| Hứa kết quả | Rủi ro pháp lý | Chỉ nói về tính năng, không hứa ROI |
| Không cập nhật CRM | Mất trace, handoff khó khăn | CRM update sau mỗi tương tác |
| Follow-up spam | Khách khó chịu, mất lead | Tối đa 3 lần, 2-3 ngày/lần |

---

## 9. Điểm chưa rõ (Open Questions / Clarifications)

1. **Pricing decision chain:** Ai cụ thể có quyền giảm giá? Cần quy trình escalate giá rõ ràng hơn.
2. **ICP chi tiết:** Cần tài liệu ICP personas từ Alex để đối chiếu khi qualification.
3. **Nurture content:** Khi lead cold, có sẵn email template / content sequence nào để nurture không, hay tự soạn?
4. **CRM staging URL:** http://127.0.0.1:8082 — cần xác nhận đây là URL luôn available trong môi trường làm việc.
5. **Handoff format chuẩn:** Cần template handoff (agent_from, agent_to, lead_id, context_summary, next_action) để thống nhất.
6. **Product knowledge base:** Tài liệu chi tiết về Auto Trading System $997, FTMO Accelerator $1,497, MQL5 services — cần để tham chiếu khi tư vấn.
7. **Sales framework cụ thể:** Nên dùng framework nào (SPIN, Challenger, MEDDIC, BANT)? Cần thống nhất để áp dụng nhất quán.

---

*Báo cáo được tạo bởi VyVy (SalesOps) trong khuôn khổ Orientation GĐ6.*
