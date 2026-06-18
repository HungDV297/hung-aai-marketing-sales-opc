# WF04: Sales Follow-up

> **Workflow ID:** WF04  
> **Tên:** Sales Follow-up  
> **Mô tả:** VyVy follow-up MQL → Discovery → Follow-up → CRM Note  

---

## Luồng xử lý

```
VyVy → Discovery → Follow-up → LinhAn → CRM Note
```

## Input

| Field              | Mô tả                              | Nguồn            |
|--------------------|------------------------------------|------------------|
| `mql_list`         | Danh sách MQL từ WF03              | EspoCRM MQL      |
| `contact_info`     | Thông tin liên hệ (email, phone)   | EspoCRM Contact  |
| `followup_config`  | Cấu hình follow-up (kênh, tần suất)| Sales Config     |
| `script_template`  | Kịch bản gọi/mail                  | Sales Library    |

## Các bước

### Bước 1: VyVy → Discovery (Khám phá nhu cầu)
- **Agent:** VyVy
- **Tool:** `espo.mql.read`, `espo.email.send`, `espo.call.log`
- **Hành động:**
  - Gửi email giới thiệu initial
  - Thực hiện discovery call
  - Ghi nhận thông tin nhu cầu khách hàng
- **Output:** Discovery Notes trong CRM

### Bước 2: VyVy → Follow-up (Theo dõi định kỳ)
- **Agent:** VyVy
- **Tool:** `espo.task.create_followup`, `espo.email.template`, `espo.crm.activity`
- **Hành động:**
  - Tạo lịch follow-up (D+1, D+3, D+7, D+14)
  - Gửi email/content phù hợp stage
  - Cập nhật activity history
- **Output:** Follow-up Schedule + Activity Log

### Bước 3: Follow-up → LinhAn (Báo cáo tiến độ)
- **Agent:** VyVy
- **Tool:** `espo.meeting.schedule`, `espo.report.create`
- **Hành động:**
  - Định kỳ (hàng tuần) báo cáo tiến độ cho LinhAn
  - Nêu rõ: MQL đang xử lý, MQL chuyển thành Opportunity, MQL lost
- **Output:** Weekly Sales Progress Report

### Bước 4: VyVy → CRM Note (Ghi chú đầy đủ)
- **Agent:** VyVy
- **Tool:** `espo.lead.update`, `espo.note.create`
- **Hành động:**
  - Ghi đầy đủ notes cho mỗi tương tác
  - Cập nhật lead status: Contacted, Meeting Scheduled, Qualified, Lost
  - Đính kèm email/call recording
- **Output:** Complete CRM Note + Activity Stream

## Output

| Field              | Mô tả                                | Định dạng |
|--------------------|--------------------------------------|-----------|
| `discovery_notes`  | Ghi chú khám phá nhu cầu             | JSON      |
| `followup_schedule`| Lịch follow-up chi tiết              | JSON      |
| `activity_log`     | Log tất cả tương tác                 | JSON      |
| `lead_status`      | Trạng thái mới nhất của Lead/MQL     | String    |
| `opportunity_flag` | Có chuyển thành Opportunity không    | Boolean   |

## Audit Log Yêu cầu

| Trường               | Mô tả                                      |
|----------------------|--------------------------------------------|
| `timestamp`          | Thời gian ghi log                          |
| `agent_id`           | Agent thực hiện (VyVy)                     |
| `task_id`            | ID của task                                |
| `campaign_id`        | ID chiến dịch                              |
| `tool_name`          | Tool được sử dụng                          |
| `entity`             | MQL / Lead / Email / Activity / Note       |
| `record_id`          | EspoCRM record ID                          |
| `action`             | discover / followup / report / note        |
| `contact_method`     | email / call / meeting / social            |
| `lead_id`            | Lead cụ thể được tương tác                 |

## Staging Object ID

| Entity      | ID                  | Ghi chú            |
|-------------|---------------------|--------------------|
| Lead        | 4abd330a48c5e82b8   | Hoa Vo             |
| Opportunity | 6db2934da044d7ece   | Opportunity mẫu    |

---

## Verified Staging Evidence

| Entity | ID | Verified |
|---|---|:---:|
| Lead | `4abd330a48c5e82b8` | yes |
| Opportunity | `6db2934da044d7ece` | yes |
| Task | `6a33d8ad5a0b1efd5` | yes |
