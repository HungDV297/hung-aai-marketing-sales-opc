# WF06: Retention Alert

> **Workflow ID:** WF06  
> **Tên:** Retention Alert  
> **Mô tả:** Theo dõi sức khỏe khách hàng → cảnh báo rủi ro → Kanban → xử lý  

---

## Luồng xử lý

```
Health Score → NguyenNga → At Risk → Kanban → LinhAn
```

## Input

| Field              | Mô tả                                      | Nguồn            |
|--------------------|--------------------------------------------|------------------|
| `health_score`     | Điểm sức khỏe khách hàng (0-100)           | EspoCRM Account  |
| `usage_metrics`    | Metrics sử dụng dịch vụ (login, feature)   | Product Analytics|
| `support_tickets`  | Số lượng/seriousness support ticket         | Support System   |
| `renewal_date`     | Ngày gia hạn hợp đồng                      | Contract         |
| `nps_score`        | Điểm NPS gần nhất                          | Survey System    |

## Các bước

### Bước 1: Health Score → NguyenNga (Theo dõi định kỳ)
- **Agent:** Hệ thống (Hermes)
- **Tool:** `espo.account.calculate_health`, `cron.scheduler`
- **Hành động:**
  - Chạy tự động hàng ngày tính health score cho mọi account
  - Health Score = weighted(usage, support, nps, renewal)
  - Gửi cảnh báo nếu score < 50
- **Output:** Health Score Report

### Bước 2: NguyenNga → At Risk (Xác định rủi ro)
- **Agent:** NguyenNga
- **Tool:** `espo.account.read_health`, `espo.account.tag`
- **Hành động:**
  - Review accounts có health score thấp
  - Phân tích nguyên nhân (ít usage, nhiều complaint, sắp hết hạn)
  - Gán tag "At Risk"
- **Output:** At Risk Account List

### Bước 3: At Risk → Kanban (Tạo task Kanban)
- **Agent:** NguyenNga
- **Tool:** `espo.task.create`, `kanban.card.create`
- **Hành động:**
  - Tạo task retention cho mỗi account At Risk
  - Đưa vào Kanban board: BACKLOG
  - Gắn mức độ ưu tiên (P1: < 30, P2: 30-50)
- **Output:** Retention Tasks in Kanban

### Bước 4: Kanban → LinhAn (Báo cáo + Phê duyệt)
- **Agent:** NguyenNga → LinhAn
- **Tool:** `espo.report.create`, `espo.task.update_status`
- **Hành động:**
  - NguyenNga tạo báo cáo retention hàng tuần
  - LinhAn review, phê duyệt kế hoạch giữ chân
- **Output:** Retention Plan (đã approve)

## Output

| Field              | Mô tả                                | Định dạng |
|--------------------|--------------------------------------|-----------|
| `at_risk_accounts` | Danh sách tài khoản rủi ro           | JSON      |
| `retention_tasks`  | Task giữ chân trong Kanban           | JSON      |
| `health_summary`   | Tổng quan sức khỏe KH                | JSON      |
| `retention_plan`   | Kế hoạch hành động giữ chân          | Document  |

## Audit Log Yêu cầu

| Trường               | Mô tả                                      |
|----------------------|--------------------------------------------|
| `timestamp`          | Thời gian ghi log                          |
| `agent_id`           | Agent thực hiện                            |
| `task_id`            | ID của task                                |
| `campaign_id`        | ID chiến dịch                              |
| `tool_name`          | Tool được sử dụng                          |
| `entity`             | Account / HealthScore / Task / Report      |
| `record_id`          | EspoCRM record ID                          |
| `action`             | calculate / tag / create_task / report     |
| `account_id`         | ID tài khoản khách hàng                    |
| `health_score_value` | Giá trị health score                        |
| `risk_level`         | P1 / P2                                    |

## Staging Object ID

| Entity   | ID                  | Ghi chú          |
|----------|---------------------|------------------|
| Account  | 6a33f57a70218b734   | Account mẫu      |
| Contact  | 6a33f59dd7f866c58   | Contact mẫu      |

---

## Verified Staging Evidence

| Entity | ID | Verified |
|---|---|:---:|
| Account | `6a33f57a70218b734` | yes |
| Contact | `6a33f59dd7f866c58` | yes |
| Audit log | `/var/log/espocrm-mcp-minimal/audit.jsonl` | yes |
