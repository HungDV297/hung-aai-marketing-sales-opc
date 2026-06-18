# WF02: Content → Lead

> **Workflow ID:** WF02  
> **Tên:** Content to Lead  
> **Mô tả:** Từ nội dung → tạo Lead qua CTA → giao cho NguyenPhuoc  

---

## Luồng xử lý

```
Content ID → Campaign ID → CTA → Lead → NguyenPhuoc
```

## Input

| Field              | Mô tả                                      | Nguồn            |
|--------------------|--------------------------------------------|------------------|
| `content_id`       | ID nội dung đã xuất bản                    | EspoCRM Content  |
| `campaign_id`      | ID chiến dịch liên quan                    | EspoCRM Campaign |
| `cta_config`       | Cấu hình CTA (button, form, link)          | Campaign Setting |
| `target_audience`  | Đối tượng mục tiêu                         | Target List      |

## Các bước

### Bước 1: Content ID → Campaign ID
- **Agent:** Hệ thống (Hermes)
- **Tool:** `espo.content.read`, `espo.campaign.read`
- **Hành động:** Xác định campaign gắn với content
- **Output:** Map Content → Campaign

### Bước 2: Campaign ID → CTA Deployment
- **Agent:** LinhAn
- **Tool:** `espo.campaign.update_cta`, `espo.email.create_campaign`
- **Hành động:** Triển khai CTA (email, landing page, social post)
- **Output:** CTA đã active trên các kênh

### Bước 3: CTA → Lead Generation
- **Agent:** Hệ thống (Hermes)
- **Tool:** `espo.lead.capture`, `webhook.form_handler`
- **Hành động:** Thu thập Lead từ form/subscription
- **Output:** Raw Lead records

### Bước 4: Lead → NguyenPhuoc
- **Agent:** Hệ thống
- **Tool:** `espo.lead.assing`, `espo.task.create`
- **Hành động:** Gán Lead mới cho NguyenPhuoc để xử lý
- **Output:** Task xử lý Lead cho NguyenPhuoc

### Bước 5: NguyenPhuoc nhận Lead
- **Agent:** NguyenPhuoc
- **Tool:** `espo.lead.read`, `espo.lead.update_status`
- **Hành động:** Nhận task, kiểm tra danh sách Lead
- **Output:** Lead qualified / chuyển WF03

## Output

| Field            | Mô tả                           | Định dạng |
|------------------|---------------------------------|-----------|
| `lead_records`   | Danh sách Lead mới              | JSON/CSV  |
| `lead_count`     | Số lượng Lead                   | Integer   |
| `source_channel` | Kênh thu thập (email/web/social)| String    |

## Audit Log Yêu cầu

| Trường               | Mô tả                                        |
|----------------------|----------------------------------------------|
| `timestamp`          | Thời gian ghi log                            |
| `agent_id`           | Agent thực hiện                              |
| `task_id`            | ID của task                                  |
| `campaign_id`        | ID chiến dịch                                |
| `tool_name`          | Tool được sử dụng                            |
| `entity`             | Content / Campaign / CTA / Lead              |
| `record_id`          | EspoCRM record ID                            |
| `action`             | link / deploy / capture / assign / receive   |
| `lead_count`         | Số Lead được tạo                             |
| `source_channel`     | Kênh nguồn của Lead                          |

## Staging Object ID

| Entity   | ID                  | Ghi chú          |
|----------|---------------------|------------------|
| Lead     | c0302f474453bb270   | Mai Dang         |

---

## Verified Staging Evidence

| Entity | ID | Verified |
|---|---|:---:|
| Lead | `c0302f474453bb270` | yes |
| Lead | `6a33d8674f134558d` | yes |
| Audit log | `/var/log/espocrm-mcp-minimal/audit.jsonl` | yes |
