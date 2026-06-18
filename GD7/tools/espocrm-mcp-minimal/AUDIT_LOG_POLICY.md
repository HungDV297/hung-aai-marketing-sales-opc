# Audit Log Policy — Chính sách ghi nhật ký kiểm toán

## Mục đích

Ghi lại mọi hành động write từ AI agent vào EspoCRM để phục vụ kiểm toán, trace lỗi, và bảo vệ dữ liệu.

## Cấu trúc Audit Log

Mỗi bản ghi audit log bao gồm các trường sau:

| Trường            | Kiểu     | Mô tả                                      | Bắt buộc |
|-------------------|----------|---------------------------------------------|----------|
| `timestamp`       | datetime | Thời điểm xảy ra hành động (UTC)            | ✓        |
| `agent_id`        | string   | ID của agent thực hiện                      | ✓        |
| `task_id`         | string   | ID của task hiện tại                        | ✗        |
| `campaign_id`     | string   | ID chiến dịch liên quan (nếu có)            | ✗        |
| `tool_name`       | string   | Tên tool được gọi                           | ✓        |
| `entity`          | string   | Entity bị tác động (Lead, Opportunity, ...) | ✓        |
| `record_id`       | string   | ID bản ghi bị tác động                      | ✓        |
| `field_changed`   | string   | Field bị thay đổi                           | ✓        |
| `before_value`    | string   | Giá trị trước khi thay đổi                  | ✓        |
| `after_value`     | string   | Giá trị sau khi thay đổi                    | ✓        |
| `approval_id`     | string   | ID phê duyệt (nếu cần approval)             | ✗        |
| `result`          | string   | Kết quả (success / failure / denied)        | ✓        |
| `error`           | text     | Chi tiết lỗi (nếu result = failure)         | ✗        |

## Định dạng lưu trữ

- **File:** JSON Lines (`/var/log/espocrm-mcp/audit.log`)
- **Rotation:** Logrotate hàng ngày, giữ 90 ngày
- **Nén:** Gzip sau 7 ngày

## Ví dụ bản ghi

```json
{
  "timestamp": "2025-06-18T10:30:00Z",
  "agent_id": "hermes-agent-01",
  "task_id": "task-abc-123",
  "campaign_id": "camp-summersale-2025",
  "tool_name": "crm_update_test_lead",
  "entity": "Lead",
  "record_id": "lead-456",
  "field_changed": "status",
  "before_value": "New",
  "after_value": "Contacted",
  "approval_id": null,
  "result": "success",
  "error": null
}
```

## Quyền truy cập audit log

- **Admin:** Đọc tất cả audit logs
- **Manager:** Đọc audit logs của team mình
- **Agent:** Không thể đọc hoặc sửa audit logs
