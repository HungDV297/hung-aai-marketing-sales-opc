# Quyết Định Áp Dụng n8n — n8n Adoption Decision

**Dự án:** Hệ thống CRM & Agent Marketing (Phòng Marketing & Sales — Linh An)
**Giai đoạn:** GĐ7 — Testing & Acceptance
**Ngày:** 18/06/2026
**Người thực hiện:** Agent Hermes (Nous Research)
**Quyết định:** 🚫 DO_NOT_INSTALL (DEFERRED)

---

## 1. Bối Cảnh

n8n là một workflow automation platform mã nguồn mở cho phép kết nối các dịch vụ khác nhau qua giao diện kéo-thả (drag-drop). Trong quá trình thiết kế hệ thống GĐ7, n8n được xem xét như một orchestration layer bổ sung cho Hermes Agent.

---

## 2. Tiêu Chí Đánh Giá

| Tiêu chí | Điểm (1-5) | Trọng số |
|---|---|---|
| Nhu cầu thực tế | 2/5 | 30% |
| Chi phí triển khai | 4/5 (tốn kém) | 20% |
| Chi phí bảo trì | 3/5 (trung bình) | 15% |
| Lợi ích so với Hermes | 2/5 (thấp) | 20% |
| Rủi ro bảo mật | 3/5 (rủi ro) | 15% |

**Điểm tổng hợp: 2.65/5 — Không khả thi ở giai đoạn này.**

---

## 3. Lý Do DO_NOT_INSTALL

### Lý do 1: Hermes Agent đã đáp ứng đủ

Hermes Agent hiện tại đã triển khai thành công **10/10 workflows nghiệp vụ**:
- Tiếp nhận & phân phối Lead
- Tự động gửi email
- Nhắc nhở follow-up
- Chuyển đổi pipeline
- Báo cáo tổng hợp
- Kiểm tra trùng lặp
- Escalation
- Audit logging

Thêm n8n vào lúc này sẽ **không giải quyết được vấn đề mới nào**.

### Lý do 2: Overscaling cho Staging

GĐ7 là staging environment với:
- 5 users
- 31 records seed data
- 10 workflows
- 1 CRM instance

n8n được thiết kế cho enterprise-scale orchestration với 50+ services. Sử dụng n8n ở staging là **over-engineering** — giống như dùng máy bay để đi chợ.

### Lý do 3: Chi phí Maintenance không tương xứng

| Khoản mục | Chi phí ước lượng |
|---|---|
| Docker container | 1 container, ~512MB RAM |
| Cấu hình & maintain | ~4 giờ/tháng |
| Backup n8n data | Thêm 1 backup job |
| Update version | Theo dõi release |
| Monitor | Thêm alert rules |

Tổng chi phí vận hành ước tính: **~6-8 giờ/tháng** — không tương xứng với lợi ích mang lại (vì Hermes đã làm được).

### Lý do 4: Tăng bề mặt tấn công (Attack Surface)

Thêm n8n đồng nghĩa với:
- Một container Docker mới cần bảo mật
- Thêm API endpoint (n8n Webhook)
- Thêm credential cần quản lý (n8n integrations)
- Audit log phân tán (CRM + MCP + n8n)

### Lý do 5: Không có yêu cầu rõ ràng từ Business

Workflow hiện tại không yêu cầu:
- Visual designer (developer có thể code)
- Multi-service orchestration (chỉ có CRM)
- Human approval flows phức tạp
- Conditional branching nâng cao

---

## 4. Điều Kiện Xem Xét Lại (Re-evaluation Criteria)

n8n sẽ được xem xét lại ở **GĐ9 (Production Scale)** nếu có các điều kiện sau:

| Điều kiện | Mô tả | Threshold |
|---|---|---|
| **Visual workflow** | Business team yêu cầu tự tạo workflow | Có request chính thức từ Sales/Marketing |
| **Multi-service** | Tích hợp thêm ≥3 services ngoài CRM | Slack, Telegram, Email Marketing, SMS |
| **Workflow complexity** | Số workflow > 25 | Hiện tại 10 |
| **Team size** | Số user > 20 | Hiện tại 5 |
| **Non-technical users** | Có non-technical user cần tự tạo workflow | Yêu cầu từ Business |

---

## 5. Kết Luận

### Quyết định cuối cùng: 🚫 DO_NOT_INSTALL (DEFERRED)

```
Không cài đặt n8n ở GĐ7 (Staging).

Lý do:
1. Hermes Agent đáp ứng đủ 10/10 workflows
2. Thêm n8n là overscaling cho staging
3. Chi phí maintenance ~6-8 giờ/tháng không tương xứng
4. Tăng attack surface không cần thiết
5. Không có yêu cầu rõ ràng từ Business

Kế hoạch:
- Re-evaluate ở GĐ9 (Production Scale)
- Thresholds: ≥3 services ngoài CRM, ≥25 workflows, hoặc request từ Business
```

---

## 6. Chữ Ký

| Vai trò | Tên | Quyết định | Ngày |
|---|---|---|---|
| Technical Lead | Agent Hermes (Nous Research) | DO_NOT_INSTALL | 18/06/2026 |
| (Chờ phê duyệt) | Phòng Marketing & Sales — Linh An | Pending | — |
