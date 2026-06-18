# NHIỆM VỤ: EspoCRM Staging + MCP Minimal Build
# Gửi: NguyenLinh
# Từ: LinhAn (Orchestrator)
# Tham chiếu: XayDungPhongMarketingSalse_OPC_GD5.md §11, §17
# Dự án: GĐ5 — Phòng Marketing-Sales OPC

---

## Tổng quan

Cần triển khai EspoCRM staging và build espocrm-mcp-minimal để 5 Agent (AlexHormozi, ThaoTran, NguyenPhuoc, VyVy, NguyenNga) có thể tương tác với CRM.

**Repo chính thức:** https://github.com/espocrm/espocrm (AGPL-3.0)

---

## Task 1: EspoCRM Staging (GD05-021)

### Yêu cầu
- Cài đặt EspoCRM trên VPS (môi trường development riêng)
- Chỉ dùng dữ liệu giả — không khách hàng thật
- Tạo ít nhất 5 test lead, 2 customer, 3 opportunity
- API key cho MCP kết nối
- Domain tạm: `crm-staging.dinhvanhung.com` (hoặc port riêng)

### Dữ liệu giả tối thiểu

```yaml
test_leads:
  - name: "Test Lead A"
    status: "New"
    source: "Website"
  - name: "Test Lead B"
    status: "Qualified"
    source: "Referral"
    assigned: "VyVy"
  - name: "Test Lead C"
    status: "In Progress"
    source: "Facebook"
    assigned: "VyVy"
  - name: "Test Lead D"
    status: "Won"
    product: "MQL5 Basic"
  - name: "Test Lead E"
    status: "Lost"
    product: "MQL5 Pro"

test_customers:
  - name: "Test Customer A"
    product: "MQL5 Basic"
    status: "Active"
  - name: "Test Customer B"
    product: "OPC Challenge"
    status: "Active"
    assigned: "NguyenNga"

test_opportunities:
  - name: "OPP-001 - MQL5 Pro"
    stage: "Proposal"
    amount: 19900000
  - name: "OPP-002 - OPC Team"
    stage: "Qualification"
    amount: 15000000
```

---

## Task 2: Build espocrm-mcp-minimal (GD05-022)

### Yêu cầu kỹ thuật
- **Ngôn ngữ:** Python (FastMCP) hoặc Node.js (MCP SDK)
- **Kết nối:** EspoCRM REST API → `https://crm-staging.dinhvanhung.com/api/v1/`
- **Kiến trúc:** MCP Server chạy Docker, port riêng, sau Caddy reverse proxy

### Tool list cần build

**System:**
- `crm_health_check` → GET /api/v1/
- `crm_get_schema` → GET /api/v1/Lead, /api/v1/Opportunity metadata
- `crm_get_pipeline` → GET /api/v1/Opportunity với group by stage

**Lead (cho VyVy, NguyenPhuoc):**
- `crm_search_leads(query, stage, assigned_to)`
- `crm_get_lead(id)`
- `crm_create_test_lead(data)` — chỉ staging
- `crm_update_test_lead(id, data)` — chỉ status + note
- `crm_add_lead_note(id, note)`
- `crm_set_next_action(id, action, date)`

**Opportunity (cho VyVy, NguyenPhuoc):**
- `crm_search_opportunities(query, stage, assigned_to)`
- `crm_get_opportunity(id)`
- `crm_update_opportunity_stage_staging(id, stage)` — chỉ staging

**Customer (cho NguyenNga, NguyenPhuoc):**
- `crm_get_customer(id)`
- `crm_update_onboarding_status_staging(id, status)`
- `crm_update_customer_health_staging(id, score)`

**Reporting (cho NguyenPhuoc, AlexHormozi):**
- `crm_get_pipeline_summary(date_range)`
- `crm_get_data_quality_summary()`

### Cấm tuyệt đối — không implement
- `delete_entity` ❌
- `bulk_delete` ❌
- `bulk_export` ❌
- `assign_role` ❌
- `create_user` ❌
- `delete_user` ❌
- `add_user_to_team` ❌
- `remove_user_from_team` ❌
- `change_permissions` ❌
- `run_raw_query` ❌
- `execute_arbitrary_code` ❌

### Security
- API key per agent qua env `MCP_ESPO_KEY_<agent>`
- Rate limit: 100 req/phút
- Audit log: JSON — ghi agent_id, tool, input, timestamp
- No admin/delete operations

### Deployment
- Dockerfile + docker-compose
- Caddy reverse proxy với auth
- Health check endpoint

---

## Task 3: Security Audit MCP (GD05-023)

Sau khi build xong, kiểm tra:
- Không có shell command injection
- Không có path traversal
- Rate limit hoạt động
- Permission enforcement (VyVy không đọc được customer của người khác)
- Audit log đầy đủ
- API key không leak

## Task 4: MCP Functional Test (GD05-024)

Chạy test flow:
```
Test Lead A → NguyenPhuoc đọc → VyVy đọc lead được giao → VyVy thêm note → NguyenPhuoc thấy stage update → Won test → NguyenNga đọc customer → NguyenNga cập nhật onboarding
```

---

### Timeline

| Mốc | Thời gian | Deliverable |
|:---:|:---------:|-------------|
| M1 | Day 1-2 | EspoCRM staging + dữ liệu giả |
| M2 | Day 2-4 | Build MCP core tools |
| M3 | Day 4-5 | Security audit + test |
| M4 | Day 5 | Bàn giao cho LinhAn |

### Liên hệ
- **LinhAn:** Khi cần phê duyệt scope
- **Hùng AAI:** Khi cần quyết định infrastructure

---

*File tạo: 2026-06-18 — LinhAn*
