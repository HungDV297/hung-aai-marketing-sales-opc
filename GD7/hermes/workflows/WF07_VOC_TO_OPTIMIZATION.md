# WF07: VOC → Optimization

> **Workflow ID:** WF07  
> **Tên:** Voice of Customer to Optimization  
> **Mô tả:** Phản hồi khách hàng → phân tích → tối ưu sản phẩm/nội dung  

---

## Luồng xử lý

```
NguyenNga → LinhAn → Alex → Thao
```

## Input

| Field              | Mô tả                                      | Nguồn            |
|--------------------|--------------------------------------------|------------------|
| `customer_feedback`| Phản hồi từ KH (survey, support, social)   | Survey/Support   |
| `nps_data`         | Dữ liệu NPS                                | Survey System    |
| `support_tickets`  | Ticket hỗ trợ                             | Support System   |
| `social_mentions`  | Nhắc đến trên mạng xã hội                  | Social Listening |
| `churn_reasons`    | Lý do rời bỏ (từ WF06)                     | Churn Survey     |

## Các bước

### Bước 1: NguyenNga → Thu thập VOC
- **Agent:** NguyenNga
- **Tool:** `espo.survey.read`, `espo.ticket.export`, `web.scrape_social`
- **Hành động:**
  - Thu thập phản hồi từ mọi kênh
  - Export support tickets có sentiment negative
  - Lấy social mentions
- **Output:** Raw VOC Data

### Bước 2: NguyenNga → LinhAn (Phân tích VOC)
- **Agent:** NguyenNga
- **Tool:** `sentiment_analyzer`, `topic_clustering`, `espo.report.create`
- **Hành động:**
  - Phân tích sentiment (positive/negative/neutral)
  - Cluster theo chủ đề (sản phẩm, dịch vụ, pricing, support)
  - Xác định top issues cần xử lý
- **Output:** VOC Analysis Report

### Bước 3: LinhAn → Alex (Yêu cầu tối ưu nội dung)
- **Agent:** LinhAn
- **Tool:** `espo.task.create`, `espo.content.update_request`
- **Hành động:**
  - Dựa trên VOC, xác định nội dung cần cập nhật
  - Giao task cho Alex sửa nội dung
- **Output:** Content Optimization Task

### Bước 4: Alex → Thao (Cập nhật thiết kế)
- **Agent:** Alex
- **Tool:** `generate_text`, `espo.content.update`
- **Hành động:**
  - Sửa nội dung dựa trên feedback
  - Gửi Thao cập nhật thiết kế nếu cần
- **Output:** Updated Content

### Bước 5: Thao → Final (Thiết kế lại)
- **Agent:** Thao
- **Tool:** `generate_image`, `espo.design.update`
- **Hành động:** Cập nhật design assets theo nội dung mới
- **Output:** Updated Design Assets

## Output

| Field              | Mô tả                                | Định dạng |
|--------------------|--------------------------------------|-----------|
| `voc_report`       | Báo cáo phân tích VOC                | Document  |
| `top_issues`       | Top vấn đề cần xử lý                 | JSON      |
| `optimized_content`| Nội dung đã tối ưu                   | Markdown  |
| `updated_designs`  | Thiết kế đã cập nhật                 | Image     |

## Audit Log Yêu cầu

| Trường               | Mô tả                                      |
|----------------------|--------------------------------------------|
| `timestamp`          | Thời gian ghi log                          |
| `agent_id`           | Agent thực hiện                            |
| `task_id`            | ID của task                                |
| `campaign_id`        | ID chiến dịch                              |
| `tool_name`          | Tool được sử dụng                          |
| `entity`             | Survey / Ticket / Report / Content / Design|
| `record_id`          | EspoCRM record ID                          |
| `action`             | collect / analyze / optimize / update      |
| `sentiment_summary`  | Tóm tắt sentiment (pos/neg/neu ratio)      |
| `issue_category`     | Chủ đề issue được xử lý                    |

## Staging Object ID

| Entity   | ID                  | Ghi chú          |
|----------|---------------------|------------------|
| Account  | 6a33f57bc03837e26   | Account mẫu      |
| Contact  | 6a33f5aa5f009997d   | Contact mẫu      |

---

## Verified Staging Evidence

| Entity | ID | Verified |
|---|---|:---:|
| Account | `6a33f57bc03837e26` | yes |
| Contact | `6a33f5aa5f009997d` | yes |
| Audit log | `/var/log/espocrm-mcp-minimal/audit.jsonl` | yes |
