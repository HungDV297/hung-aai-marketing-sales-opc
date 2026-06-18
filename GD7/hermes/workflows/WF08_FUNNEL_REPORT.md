# WF08: Funnel Report

> **Workflow ID:** WF08  
> **Tên:** Funnel Report  
> **Mô tả:** Tổng hợp báo cáo phễu bán hàng từ đầu đến cuối  

---

## Luồng xử lý

```
NguyenPhuoc → Funnel → LinhAn → Alex
```

## Input

| Field                | Mô tả                                      | Nguồn            |
|----------------------|--------------------------------------------|------------------|
| `campaign_id`        | ID chiến dịch                              | EspoCRM Campaign |
| `date_range`         | Khoảng thời gian báo cáo                   | Config           |
| `funnel_metrics`     | Metrics phễu (impression → lead → mql → opp → won) | EspoCRM |

## Các bước

### Bước 1: NguyenPhuoc → Thu thập dữ liệu phễu
- **Agent:** NguyenPhuoc
- **Tool:** `espo.campaign.read`, `espo.report.funnel_export`
- **Hành động:**
  - Export dữ liệu từ EspoCRM campaign
  - Gồm: impressions, clicks, leads, mqls, opportunities, won
- **Output:** Raw Funnel Data

### Bước 2: NguyenPhuoc → Phân tích phễu
- **Agent:** NguyenPhuoc
- **Tool:** `espo.report.create`, `data_analyzer`
- **Hành động:**
  - Tính conversion rate từng stage
  - So sánh với target/KPI
  - Xác định bottlenecks (nơi drop-off nhiều nhất)
- **Output:** Funnel Analysis Report

### Bước 3: Funnel → LinhAn (Review + Insights)
- **Agent:** LinhAn
- **Tool:** `espo.report.read`, `espo.report.approve`
- **Hành động:**
  - Review báo cáo funnel
  - Thêm insights chiến lược
  - Xác định các vấn đề cần giải quyết
- **Output:** Approved Funnel Report with Insights

### Bước 4: LinhAn → Alex (Hành động từ báo cáo)
- **Agent:** LinhAn
- **Tool:** `espo.task.create`, `espo.content.update_request`
- **Hành động:**
  - Dựa trên bottlenecks, tạo task tối ưu content
  - Giao Alex cải thiện nội dung ở stage yếu
- **Output:** Optimization Tasks

### Bước 5: Tổng hợp báo cáo cuối kỳ
- **Agent:** NguyenPhuoc
- **Tool:** `generate_text`, `espo.report.finalize`
- **Hành động:** Tạo báo cáo tổng hợp cuối kỳ
- **Output:** Final Funnel Report PDF/Markdown

## Output

| Field                | Mô tả                                | Định dạng |
|----------------------|--------------------------------------|-----------|
| `funnel_report`      | Báo cáo phễu đầy đủ                  | Document  |
| `conversion_rates`   | Tỷ lệ chuyển đổi từng stage          | JSON      |
| `bottlenecks`        | Điểm nghẽn trong phễu                | JSON      |
| `optimization_tasks` | Task tối ưu cho bottlenecks           | JSON      |
| `kpi_comparison`     | So sánh KPI thực tế vs target        | JSON      |

## Audit Log Yêu cầu

| Trường               | Mô tả                                      |
|----------------------|--------------------------------------------|
| `timestamp`          | Thời gian ghi log                          |
| `agent_id`           | Agent thực hiện                            |
| `task_id`            | ID của task                                |
| `campaign_id`        | ID chiến dịch                              |
| `tool_name`          | Tool được sử dụng                          |
| `entity`             | Campaign / Report / Task / Content         |
| `record_id`          | EspoCRM record ID                          |
| `action`             | export / analyze / review / optimize       |
| `report_type`        | funnel / conversion / kpi                  |
| `date_range_start`   | Ngày bắt đầu báo cáo                       |
| `date_range_end`     | Ngày kết thúc báo cáo                      |

## Staging Object ID

| Entity      | ID                  | Ghi chú            |
|-------------|---------------------|--------------------|
| Lead        | 6a33d8674f134558d   | Test Lead MCP      |
| Lead        | f1b99d1a4033791a0   | Long Do            |
| Lead        | c0302f474453bb270   | Mai Dang           |
| Lead        | 8fa0122d84dae22ba   | Minh Le            |
| Lead        | 4abd330a48c5e82b8   | Hoa Vo             |
| Lead        | 2233e1cac05d13f48   | Lan Pham           |
| Account     | da43f4b9567b80d65   | Account mẫu        |
| Account     | 1ae8eec44ab6db775   | Account mẫu        |
| Account     | 6a33f57a70218b734   | Account mẫu        |
| Account     | 6a33f57bc03837e26   | Account mẫu        |
| Account     | 6a33f583b35c1d1b8   | Account mẫu        |
| Contact     | e54ef0a3c92eb3dd7   | Contact mẫu        |
| Contact     | 92da4c529694dd120   | Contact mẫu        |
| Contact     | 6a33f59dd7f866c58   | Contact mẫu        |
| Contact     | 6a33f5aa5f009997d   | Contact mẫu        |
| Contact     | 6a33f5abc7847cd8e   | Contact mẫu        |
| Opportunity | 78c7aa6f87374a35c   | Opportunity mẫu    |
| Opportunity | 6db2934da044d7ece   | Opportunity mẫu    |
| Opportunity | 3dacbdf1da6eb4020   | Opportunity mẫu    |
| Opportunity | 6a33f5c23bd192124   | Opportunity mẫu    |
| Opportunity | 6a33f5c0e5c6ca004   | Opportunity mẫu    |
| Opportunity | 6a33f5b910cc19dfd   | Opportunity mẫu    |
| Opportunity | 6a33f5b7bac39400f   | Opportunity mẫu    |

---

## Verified Staging Evidence

| Entity | Evidence | Verified |
|---|---|:---:|
| Leads | 26 imported, sampled IDs listed in workflow | yes |
| Accounts | 5 imported | yes |
| Opportunities | 7 imported | yes |
