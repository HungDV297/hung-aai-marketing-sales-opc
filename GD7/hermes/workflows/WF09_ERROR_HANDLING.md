# WF09: Error Handling

> **Workflow ID:** WF09  
> **Tên:** Error Handling & Incident Response  
> **Mô tả:** Xử lý lỗi → dừng workflow → log → incident → escalate → RCA  

---

## Luồng xử lý

```
Lỗi → Dừng → Log → Incident → NguyenLinh → RCA
```

## Input

| Field              | Mô tả                                      | Nguồn            |
|--------------------|--------------------------------------------|------------------|
| `error_details`    | Chi tiết lỗi (type, message, stack trace)  | Hệ thống         |
| `context`          | Ngữ cảnh lỗi (task, agent, tool)           | Workflow Engine  |
| `retry_count`      | Số lần thử lại                             | Retry Config     |

## Các bước

### Bước 1: Phát hiện Lỗi → Dừng Workflow
- **Agent:** Hệ thống (Hermes Error Handler)
- **Tool:** `workflow.pause`, `workflow.rollback`
- **Hành động:**
  - Phát hiện exception trong workflow execution
  - Dừng workflow ngay lập tức
  - Rollback các thay đổi nếu có thể
- **Output:** Workflow Paused + Error Details Captured

### Bước 2: Dừng → Log (Ghi log lỗi)
- **Agent:** Hệ thống
- **Tool:** `audit.log_error`, `file_system.save_error`
- **Hành động:**
  - Ghi đầy đủ error details vào audit log
  - Lưu snapshot của workflow state
  - Đánh dấu task status → FAILED
- **Output:** Error Log Entry

### Bước 3: Log → Incident (Tạo Incident)
- **Agent:** Hệ thống
- **Tool:** `espo.incident.create`, `notification.send`
- **Hành động:**
  - Tạo Incident record trong EspoCRM
  - Phân loại mức độ (Critical / Major / Minor)
  - Gửi notification đến NguyenLinh
- **Output:** Incident Record

### Bước 4: Incident → NguyenLinh (Xử lý Incident)
- **Agent:** NguyenLinh
- **Tool:** `espo.incident.read`, `espo.incident.update`, `workflow.resume`
- **Hành động:**
  - Review incident details
  - Xác định nguyên nhân
  - Quyết định: fix & resume hoặc cancel
- **Output:** Incident Resolution Decision

### Bước 5: NguyenLinh → RCA (Root Cause Analysis)
- **Agent:** NguyenLinh (có thể phối hợp với agent liên quan)
- **Tool:** `espo.incident.rca`, `document.create`
- **Hành động:**
  - Phân tích nguyên nhân gốc rễ
  - Tạo RCA document
  - Đề xuất biện pháp phòng ngừa
- **Output:** RCA Document

### Bước 6: RCA → Cập nhật hệ thống
- **Agent:** NguyenLinh
- **Tool:** `workflow.update`, `config.update`, `rule.add_prevention`
- **Hành động:**
  - Cập nhật workflow để phòng ngừa lỗi tương tự
  - Thêm validation rules
  - Cập nhật error handling documentation
- **Output:** Updated Workflow Config + Prevention Rules

## Output

| Field              | Mô tả                                | Định dạng |
|--------------------|--------------------------------------|-----------|
| `error_log`        | Log lỗi chi tiết                     | JSON      |
| `incident_record`  | Incident trong CRM                   | Object    |
| `rca_document`     | Phân tích nguyên nhân gốc rễ         | Document  |
| `prevention_rules` | Rules phòng ngừa                     | YAML      |
| `fix_action`       | Hành động fix (resume / cancel)      | String    |

## Audit Log Yêu cầu

| Trường                    | Mô tả                                      |
|---------------------------|--------------------------------------------|
| `timestamp`               | Thời gian ghi log                          |
| `agent_id`                | Agent thực hiện                            |
| `task_id`                 | ID của task gốc                            |
| `campaign_id`             | ID chiến dịch                              |
| `tool_name`               | Tool gây lỗi                               |
| `entity`                  | Error / Incident / RCA / Workflow          |
| `record_id`               | EspoCRM record ID                          |
| `action`                  | pause / log / create_incident / rca / fix  |
| `error_type`              | Loại lỗi (timeout / permission / data / ...) |
| `error_severity`          | critical / major / minor                   |
| `incident_id`             | ID của incident                            |
| `resolution_time_hours`   | Thời gian xử lý incident                   |
| `root_cause`              | Nguyên nhân gốc rễ                         |

## Staging Object ID

| Entity     | Đường dẫn / ID          | Ghi chú                            |
|------------|-------------------------|------------------------------------|
| MCP Audit  | /var/log/espocrm-mcp-minimal/ | Thư mục audit log MCP        |
| Reference  | audit.jsonl              | File audit log chi tiết            |

---

## Verified Staging Evidence

| Evidence | ID / Path | Verified |
|---|---|:---:|
| Task | `6a33d8ad5a0b1efd5` | yes |
| Audit log | `/var/log/espocrm-mcp-minimal/audit.jsonl` | yes |
| Error entity | Spec only; no persistent Error entity in EspoCRM staging | n/a |
