# WF10: Audit Log

> **Workflow ID:** WF10  
> **Tên:** Audit Log & Compliance  
> **Mô tả:** Ghi log mọi write action trong hệ thống Hermes  

---

## Nguyên tắc

> **Mọi write action PHẢI được ghi audit log.** Không có ngoại lệ.

Write action bao gồm:
- Tạo / Cập nhật / Xóa record trong EspoCRM
- Ghi file vào filesystem
- Gửi email / notification
- Chuyển trạng thái Kanban
- Handoff task
- Escalate
- Tạo incident

---

## Cấu trúc Audit Log Entry

### YAML Format

```yaml
# ============================================================
# AUDIT LOG ENTRY — MẪU CHUẨN
# ============================================================
audit_id: "AUDIT-{YYYYMMDD}-{seq:06d}"      # ID tự sinh
timestamp: "{YYYY-MM-DD HH:mm:ss.SSS}"       # Độ chính xác millisecond

agent_id: "{agent_name}"                     # Agent thực hiện action
task_id: "TASK-{YYYYMMDD}-{seq:04d}"         # Task liên quan
campaign_id: "CAMP-{campaign_seq}"           # Campaign liên quan

# --- Thông tin action ---
tool_name: "{tool_name}"                     # Tool được sử dụng
action: "create | update | delete | handoff | escalate | status_change | approve | reject"

# --- Entity bị ảnh hưởng ---
entity: "{entity_type}"                      # Loại entity (Lead, Campaign, Task, Content, ...)
record_id: "{espo_record_id}"                # ID record trong EspoCRM
field_changes:                               # Các field bị thay đổi (nếu update)
  - field: "{field_name}"
    old_value: "{old_value}"
    new_value: "{new_value}"

# --- Status tracking ---
from_status: "{kanban_status}"               # Trạng thái trước (nếu có)
to_status: "{kanban_status}"                 # Trạng thái sau (nếu có)
status_reason: "{lý do thay đổi}"            # Lý do thay đổi trạng thái

# --- Context ---
context:                                     # Thông tin bổ sung
  workflow_id: "WF{nn}"
  step: "{step_number}"
  input_snapshot: "{path_to_snapshot}"       # Snapshot input (nếu cần)
  output_snapshot: "{path_to_snapshot}"      # Snapshot output (nếu cần)
  error:                                     # Nếu action thất bại
    code: "{error_code}"
    message: "{error_message}"
    stack_trace: "{stack_trace}"             # Nếu có

# --- Compliance ---
data_classification: "internal | confidential | restricted | public"
compliance_tags:                              # Tags tuân thủ
  - "gdpr"
  - "pci"
  - "sox"
  - "internal_policy"

# --- EspoCRM ---
espo_object_id: "{espo_crm_object_id}"
espo_object_type: "AuditLog"
```

### Ví dụ Audit Log Entry

```yaml
audit_id: "AUDIT-20260618-000001"
timestamp: "2026-06-18 09:15:30.452"
agent_id: "Alex"
task_id: "TASK-20260618-0001"
campaign_id: "CAMP-2026-001"
tool_name: "generate_text"
action: "update"
entity: "Content"
field_changes:
  - field: "body"
    old_value: ""
    new_value: "[Content v1 — 1024 words]"
  - field: "seo_score"
    old_value: "0"
    new_value: "82"
from_status: "IN_PROGRESS"
to_status: "REVIEW"
status_reason: "Content draft hoàn thành, gửi review"
context:
  workflow_id: "WF01"
  step: 3
  input_snapshot: "/data/audit/snapshots/TASK-20260618-0001/input_03.json"
  output_snapshot: "/data/audit/snapshots/TASK-20260618-0001/output_03.json"
data_classification: "internal"
compliance_tags:
  - "internal_policy"
espo_object_id: ""
espo_object_type: "AuditLog"
```

---

## Nơi lưu trữ Audit Log

| Mức          | Đường dẫn / Hệ thống                        | Thời gian lưu |
|--------------|---------------------------------------------|---------------|
| Local        | `/data/audit/logs/{YYYY}/{MM}/{DD}/`        | 90 ngày       |
| Archive      | `/data/audit/archive/{YYYY}/{MM}/`          | 1 năm         |
| EspoCRM      | `AuditLog` entity                           | Vô thời hạn   |
| Backup       | Upload lên S3 mỗi ngày                       | 7 năm         |

---

## Quy tắc Audit Log

1. **Bất kỳ tool call nào làm thay đổi dữ liệu** phải tạo audit log
2. **Audit log phải được ghi TRƯỚC khi action được thực thi** (write-ahead)
3. **Nếu action thất bại**, cập nhật error field trong audit log
4. **Không được sửa/xóa audit log** — chỉ append
5. **Định kỳ (hàng tháng)** chạy audit review để phát hiện bất thường
6. **Audit log search** có sẵn qua EspoCRM interface

## Bảng tổng hợp Write Actions cần log

| Workflow | Tool/Entity           | Bắt buộc log | Tần suất dự kiến |
|----------|-----------------------|--------------|------------------|
| WF01-WF10| EspoCRM.*.create      | ✅           | Mỗi create       |
| WF01-WF10| EspoCRM.*.update      | ✅           | Mỗi update       |
| WF01-WF10| EspoCRM.*.delete      | ✅           | Hiếm             |
| WF01-WF10| Kanban.status_change  | ✅           | Mỗi status change|
| WF01-WF10| Handoff.create        | ✅           | Mỗi handoff      |
| WF03     | Lead.scorer           | ✅           | Mỗi batch score  |
| WF06     | Health.calculate      | ✅           | Hàng ngày        |
| WF07     | Sentiment.analyze     | ✅           | Mỗi batch        |
| WF09     | Incident.create       | ✅           | Mỗi incident     |
| Tất cả   | File.write            | ✅           | Mỗi file write   |

## Staging Object ID

| File      | Đường dẫn                                       | Ghi chú            |
|-----------|--------------------------------------------------|--------------------|
| Audit Log | /var/log/espocrm-mcp-minimal/audit.jsonl         | Audit log file     |

---

## Verified Staging Evidence

| Evidence | ID / Path | Verified |
|---|---|:---:|
| Audit log | `/var/log/espocrm-mcp-minimal/audit.jsonl` | yes |
| Lead write sample | `6a33d8674f134558d` | yes |
| Opportunity write sample | `78c7aa6f87374a35c` | yes |
| Account health sample | `da43f4b9567b80d65` | yes |
