# Alert Rules — Quy tắc cảnh báo

## Mức độ cảnh báo

| Mức độ    | Màu sắc | Mô tả                                    | Hành động                  |
|-----------|---------|------------------------------------------|----------------------------|
| INFO      | 🔵 Xanh | Sự kiện thông thường, không cần can thiệp | Ghi log                    |
| WARNING   | 🟡 Vàng | Tiềm ẩn rủi ro, cần theo dõi             | Gửi thông báo Slack        |
| HIGH      | 🟠 Cam  | Vấn đề nghiêm trọng, cần xử lý trong giờ | Gửi email + Slack          |
| CRITICAL  | 🔴 Đỏ   | Hệ thống ngừng hoạt động, xử lý ngay     | Gửi SMS + PagerDuty + Slack |

---

## Danh sách Alert Rules

### Rule 1: MCP Server Down
- **Mức độ:** CRITICAL
- **Điều kiện:** Health check thất bại 3 lần liên tiếp (≥ 45s không phản hồi)
- **Thông báo:** Slack #espocrm-alerts + SMS on-call
- **Thời gian phản hồi:** 5 phút

### Rule 2: EspoCRM API Unreachable
- **Mức độ:** CRITICAL
- **Điều kiện:** `/api/v1/Ping` trả về != 200
- **Thông báo:** Slack #espocrm-alerts + email
- **Thời gian phản hồi:** 5 phút

### Rule 3: Database Connection Lost
- **Mức độ:** CRITICAL
- **Điều kiện:** `pg_isready` thất bại
- **Thông báo:** Slack #espocrm-alerts + PagerDuty
- **Thời gian phản hồi:** 3 phút

### Rule 4: Rate Limit Gần Ngưỡng
- **Mức độ:** WARNING
- **Điều kiện:** Số request > 80/phút
- **Thông báo:** Slack #espocrm-alerts
- **Thời gian phản hồi:** 15 phút

### Rule 5: Rate Limit Đã Đạt Ngưỡng
- **Mức độ:** HIGH
- **Điều kiện:** Số request = 100/phút (bắt đầu từ chối)
- **Thông báo:** Slack #espocrm-alerts + email
- **Thời gian phản hồi:** 10 phút

### Rule 6: Audit Log Lỗi Cao
- **Mức độ:** HIGH
- **Điều kiện:** > 10 lỗi audit trong 5 phút
- **Thông báo:** Slack #espocrm-alerts
- **Thời gian phản hồi:** 10 phút

### Rule 7: Staging Guard Vi Phạm
- **Mức độ:** CRITICAL
- **Điều kiện:** Phát hiện tool staging gọi trên production
- **Thông báo:** Slack #espocrm-security + email on-call
- **Thời gian phản hồi:** 2 phút

### Rule 8: Disk Usage Cao
- **Mức độ:** WARNING → HIGH
- **Điều kiện:** Disk > 80% (WARNING), > 95% (HIGH)
- **Thông báo:** Slack #devops
- **Thời gian phản hồi:** 30 phút (WARNING), 15 phút (HIGH)

### Rule 9: Denied Tool Attempt
- **Mức độ:** WARNING
- **Điều kiện:** Tool trong denylist bị gọi
- **Thông báo:** Slack #espocrm-security
- **Thời gian phản hồi:** 30 phút

### Rule 10: Field Violation
- **Mức độ:** WARNING
- **Điều kiện:** Cố gắng ghi field không trong allowlist
- **Thông báo:** Slack #espocrm-alerts
- **Thời gian phản hồi:** 30 phút

---

## Sơ đồ escalation

```
CRITICAL → Slack + SMS + PagerDuty → 5 phút không xử lý → Gọi điện on-call
HIGH     → Slack + Email          → 15 phút không xử lý → Gán ticket P1
WARNING  → Slack                  → 30 phút không xử lý → Tạo ticket P2
INFO     → Log                    → Không cần theo dõi
```
