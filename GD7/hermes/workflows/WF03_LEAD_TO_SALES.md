# WF03: Lead → Sales

> **Workflow ID:** WF03  
> **Tên:** Lead to Sales  
> **Mô tả:** Xử lý Lead → chấm điểm → MQL → giao cho VyVy Sales  

---

## Luồng xử lý

```
Lead → NguyenPhuoc → Score → MQL → LinhAn → VyVy
```

## Input

| Field              | Mô tả                              | Nguồn            |
|--------------------|------------------------------------|------------------|
| `lead_list`        | Danh sách Lead raw                 | EspoCRM Lead     |
| `scoring_rules`    | Rules chấm điểm (demographic, behavioral) | Campaign Config |
| `mql_threshold`    | Ngưỡng điểm MQL (mặc định: 70)     | Setting          |

## Các bước

### Bước 1: Lead → NguyenPhuoc (Nhận Lead)
- **Agent:** Hệ thống / NguyenPhuoc
- **Tool:** `espo.lead.read`, `espo.task.accept`
- **Hành động:** NguyenPhuoc nhận danh sách Lead từ WF02
- **Output:** Lead list confirmed

### Bước 2: NguyenPhuoc → Score (Chấm điểm Lead)
- **Agent:** NguyenPhuoc
- **Tool:** `lead_scorer`, `espo.lead.calculate_score`, `data_deduplicator`
- **Hành động:**
  - Clean data (dedup, validate email/phone)
  - Chấm điểm từng Lead dựa trên scoring rules
  - Phân loại: Hot (80-100), Warm (50-79), Cold (0-49)
- **Output:** Scored Lead list

### Bước 3: Score → MQL (Xác định MQL)
- **Agent:** NguyenPhuoc
- **Tool:** `espo.lead.convert_to_mql`, `espo.target_list.add`
- **Hành động:** Lead đạt ≥ 70 điểm → chuyển thành MQL
- **Output:** MQL records trong EspoCRM

### Bước 4: MQL → LinhAn (Phê duyệt MQL)
- **Agent:** LinhAn
- **Tool:** `espo.mql.review`, `espo.task.approve`
- **Hành động:** LinhAn review danh sách MQL, phê duyệt
- **Output:** Approved MQL list

### Bước 5: MQL → VyVy (Bàn giao Sales)
- **Agent:** LinhAn
- **Tool:** `espo.task.handoff`, `espo.lead.assign_to_user`
- **Hành động:** Bàn giao MQL cho VyVy, tạo Sales task
- **Output:** Sales task + MQL assigned

## Output

| Field            | Mô tả                           | Định dạng |
|------------------|---------------------------------|-----------|
| `mql_list`       | Danh sách MQL                   | JSON      |
| `mql_count`      | Số lượng MQL                    | Integer   |
| `score_summary`  | Phân phối điểm (avg, min, max)  | JSON      |
| `hot_leads`      | Lead ưu tiên (score ≥ 80)       | JSON      |

## Audit Log Yêu cầu

| Trường               | Mô tả                                      |
|----------------------|--------------------------------------------|
| `timestamp`          | Thời gian ghi log                          |
| `agent_id`           | Agent thực hiện                            |
| `task_id`            | ID của task                                |
| `campaign_id`        | ID chiến dịch                              |
| `tool_name`          | Tool được sử dụng                          |
| `entity`             | Lead / MQL / Score / Task                  |
| `record_id`          | EspoCRM record ID                          |
| `action`             | score / convert / approve / handoff        |
| `lead_count`         | Số Lead xử lý                              |
| `mql_count`          | Số MQL tạo ra                              |
| `score_distribution` | Thống kê điểm (min/max/avg)                |

## Staging Object ID

| Entity      | ID                  | Ghi chú            |
|-------------|---------------------|--------------------|
| Lead        | 8fa0122d84dae22ba   | Minh Le            |
| Opportunity | 78c7aa6f87374a35c   | Opportunity mẫu    |

---

## Verified Staging Evidence

| Entity | ID | Verified |
|---|---|:---:|
| Lead | `8fa0122d84dae22ba` | yes |
| Opportunity | `78c7aa6f87374a35c` | yes |
| Audit log | `/var/log/espocrm-mcp-minimal/audit.jsonl` | yes |
