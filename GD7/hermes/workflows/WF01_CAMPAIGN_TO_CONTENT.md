# WF01: Campaign → Content

> **Workflow ID:** WF01  
> **Tên:** Campaign to Content  
> **Mô tả:** Từ brief chiến dịch → sản xuất nội dung hoàn chỉnh  

---

## Luồng xử lý

```
Hùng → LinhAn → Alex → LinhAn → Thao → LinhAn
```

## Input

| Field              | Mô tả                              | Nguồn            |
|--------------------|------------------------------------|------------------|
| `campaign_brief`   | Brief chiến dịch từ Hùng           | EspoCRM Campaign |
| `creative_brief`   | Yêu cầu sáng tạo (brand, tone, mục tiêu) | Hùng         |
| `target_audience`  | Chân dung khách hàng mục tiêu      | EspoCRM Target List |
| `budget_limit`     | Ngân sách cho content              | Campaign Budget  |

## Các bước

### Bước 1: Hùng → LinhAn (Campaign Brief → Approval)
- **Agent:** Hùng
- **Tool:** `espo.campaign.create` / `espo.campaign.update`
- **Hành động:** Tạo/duyệt campaign brief trong EspoCRM
- **Output:** Campaign Brief hoàn chỉnh (Campaign Object)

### Bước 2: LinhAn → Alex (Brief → Content Plan)
- **Agent:** LinhAn
- **Tool:** `espo.task.create`, `generate_text`
- **Hành động:** Phân tích brief, tạo content plan, giao task cho Alex
- **Output:** Task content + Content Plan Document

### Bước 3: Alex → LinhAn (Content Creation → Draft)
- **Agent:** Alex
- **Tool:** `generate_text`, `seo_analyzer`, `espo.content.create`
- **Hành động:** Viết content dựa trên brief, optimize SEO
- **Output:** Content Draft v1

### Bước 4: LinhAn → Alex (Review → Feedback/Approve)
- **Agent:** LinhAn
- **Tool:** `espo.content.update`, `espo.task.update_status`
- **Hành động:** Review content, phê duyệt hoặc yêu cầu sửa
- **Output:** Content đã review (approved/feedback)

### Bước 5: Alex → Thao (Final Content → Design)
- **Agent:** Alex (hoặc LinhAn nếu Alex bận)
- **Tool:** `espo.task.handoff`, `espo.design.request`
- **Hành động:** Bàn giao content đã duyệt cho Thao thiết kế
- **Output:** Design Brief + Content Final

### Bước 6: Thao → LinhAn (Design → Final Approval)
- **Agent:** Thao
- **Tool:** `generate_image`, `espo.design.submit`
- **Hành động:** Thiết kế visual assets, gửi duyệt
- **Output:** Design Assets hoàn chỉnh

## Output

| Field              | Mô tả                           | Định dạng |
|--------------------|---------------------------------|-----------|
| `final_content`    | Nội dung hoàn chỉnh             | Markdown  |
| `design_assets`    | Thiết kế kèm theo               | Image/PNG |
| `content_status`   | Trạng thái xuất bản             | String    |

## Audit Log Yêu cầu

| Trường               | Mô tả                                          |
|----------------------|------------------------------------------------|
| `timestamp`          | Thời gian ghi log                              |
| `agent_id`           | Agent thực hiện                                |
| `task_id`            | ID của task                                    |
| `campaign_id`        | ID chiến dịch                                  |
| `tool_name`          | Tool được sử dụng                              |
| `entity`             | Entity (Campaign, Content, Task, Design)       |
| `record_id`          | EspoCRM record ID                              |
| `action`             | create / update / handoff / approve / reject   |
| `from_status`        | Trạng thái trước khi action                    |
| `to_status`          | Trạng thái sau khi action                      |
| `duration_hours`     | Thời gian xử lý bước này                       |

## Staging Object ID

| Entity   | ID                  | Ghi chú          |
|----------|---------------------|------------------|
| Lead     | 6a33d8674f134558d   | Test Lead MCP    |

---

## Verified Staging Evidence

| Entity | ID | Verified |
|---|---|:---:|
| Lead | `6a33d8674f134558d` | yes |
| Task | `6a33d8ad5a0b1efd5` | yes |
| Audit log | `/var/log/espocrm-mcp-minimal/audit.jsonl` | yes |
