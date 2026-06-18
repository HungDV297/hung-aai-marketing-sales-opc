# WF05: Won → Onboarding

> **Workflow ID:** WF05  
> **Tên:** Won to Onboarding  
> **Mô tả:** Khi Opportunity Won → chuyển giao cho CSM NguyenNga  

---

## Luồng xử lý

```
Opportunity → VyVy → LinhAn → CRM Won → Handoff → NguyenNga
```

## Input

| Field                | Mô tả                              | Nguồn            |
|----------------------|------------------------------------|------------------|
| `opportunity_id`     | ID cơ hội đã thắng                 | EspoCRM Opp      |
| `contract_details`   | Chi tiết hợp đồng (gói, giá, hạn)  | Contract Module  |
| `customer_contacts`  | Thông tin liên hệ khách hàng       | EspoCRM Contact  |
| `special_requirements` | Yêu cầu đặc biệt (nếu có)        | Opp Notes        |

## Các bước

### Bước 1: Opportunity → VyVy (Xác nhận Won)
- **Agent:** VyVy
- **Tool:** `espo.opportunity.won`, `espo.opportunity.update_stage`
- **Hành động:** Cập nhật Opportunity stage = "Closed Won"
- **Output:** Opportunity Won Confirmed

### Bước 2: VyVy → LinhAn (Báo cáo thắng)
- **Agent:** VyVy
- **Tool:** `espo.task.create`, `espo.report.won_deal`
- **Hành động:** Tạo báo cáo chiến thắng, gửi LinhAn
- **Output:** Won Deal Summary

### Bước 3: LinhAn → CRM Won (Cập nhật CRM)
- **Agent:** LinhAn
- **Tool:** `espo.account.update`, `espo.contract.create`
- **Hành động:**
  - Cập nhật Account status thành "Customer"
  - Tạo Contract record
  - Gắn contract với Account + Contact
- **Output:** Account + Contract trong CRM

### Bước 4: CRM Won → Handoff (Tạo handoff package)
- **Agent:** LinhAn
- **Tool:** `espo.task.handoff`, `espo.document.create`
- **Hành động:**
  - Tổng hợp tất cả thông tin khách hàng
  - Tạo handoff package (contract, contacts, notes, special reqs)
- **Output:** Handoff Package Document

### Bước 5: Handoff → NguyenNga (Bàn giao CSM)
- **Agent:** LinhAn
- **Tool:** `espo.user.assign`, `espo.task.handoff_complete`
- **Hành động:** Bàn giao khách hàng cho NguyenNga (CSM)
- **Output:** Customer assigned to NguyenNga + Onboarding Task

## Output

| Field                | Mô tả                                | Định dạng |
|----------------------|--------------------------------------|-----------|
| `onboarding_task`    | Task Onboarding cho NguyenNga        | JSON      |
| `handoff_package`    | Gói thông tin bàn giao               | Document  |
| `customer_account`   | Account khách hàng trong CRM         | Object    |
| `contract_record`    | Hợp đồng trong CRM                   | Object    |

## Audit Log Yêu cầu

| Trường               | Mô tả                                      |
|----------------------|--------------------------------------------|
| `timestamp`          | Thời gian ghi log                          |
| `agent_id`           | Agent thực hiện                            |
| `task_id`            | ID của task                                |
| `campaign_id`        | ID chiến dịch                              |
| `tool_name`          | Tool được sử dụng                          |
| `entity`             | Opportunity / Account / Contract / Handoff |
| `record_id`          | EspoCRM record ID                          |
| `action`             | won / report / update / handoff / assign   |
| `opportunity_amount` | Giá trị hợp đồng                           |
| `customer_name`      | Tên khách hàng                             |

## Staging Object ID

| Entity      | ID                  | Ghi chú            |
|-------------|---------------------|--------------------|
| Account     | da43f4b9567b80d65   | Account mẫu        |
| Opportunity | 6a33f5b910cc19dfd   | Opportunity mẫu    |
| Contact     | e54ef0a3c92eb3dd7   | Contact mẫu        |

---

## Verified Staging Evidence

| Entity | ID | Verified |
|---|---|:---:|
| Account | `da43f4b9567b80d65` | yes |
| Contact | `e54ef0a3c92eb3dd7` | yes |
| Opportunity | `6a33f5b910cc19dfd` | yes |
