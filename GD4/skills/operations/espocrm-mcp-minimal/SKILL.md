---
name: espocrm-mcp-minimal
description: "SPEC: Xây dựng MCP server EspoCRM tối giản cho Hermes Agent — least privilege, scope per agent, không admin/delete. Triển khai bởi NguyenLinh"
version: 1.0.0-dev
agent: NguyenPhuoc
assignee: NguyenLinh
category: Operations/Infrastructure
priority: CRITICAL
tools:
  - terminal
  - file
  - espocrm
inputs:
  - crm_schema
  - agent_permissions
outputs:
  - mcp_server_code
  - agent_tool_configs
  - security_audit
---

# EspoCRM MCP Minimal — BUILD SPEC

## Tổng Quan

Skill `espocrm-mcp-minimal` là đặc tả xây dựng (BUILD spec) cho **NguyenLinh** triển khai MCP server kết nối EspoCRM REST API. MCP server này cấp các tool cho Hermes Agent truy vấn và thao tác dữ liệu CRM theo nguyên tắc **least privilege** — mỗi agent chỉ thấy và dùng đúng tool trong scope được phân quyền.

**Người giao spec:** NguyenPhuoc (Lead Agent Architect)
**Người xây dựng:** NguyenLinh (MCP Server Developer)
**Hạn hoàn thành:** Theo GD4 Timeline
**Mức ưu tiên:** CRITICAL — đây là cổng kết nối CRM duy nhất cho toàn bộ Hermes Agent

---

## Phần 1: Yêu Cầu Chức Năng

### 1.1 MCP Server Core

MCP server phải được xây dựng bằng **Python (FastMCP)** hoặc **Node.js (MCP SDK)** — ưu tiên Python FastMCP do stack thống nhất với Hermes Agent.

Kết nối đến EspoCRM REST API tại endpoint: `https://crm.dinhvanhung.com/api/v1/`

MCP server phải:
- Khởi tạo kết nối authenticated qua API key
- Expose các tool dưới dạng MCP tool definitions
- Validate input schema cho từng tool
- Trả về kết quả theo định dạng MCP chuẩn (JSON-RPC)
- Ghi audit log MỌI lần gọi tool (ai gọi, tool gì, params, timestamp, kết quả/thất bại)

### 1.2 Công Nghệ Yêu Cầu

| Thành phần | Lựa chọn ưu tiên | Lựa chọn thay thế |
|------------|------------------|-------------------|
| Language | Python 3.12+ | Node.js 20+ |
| MCP Framework | FastMCP | @modelcontextprotocol/sdk |
| HTTP Client | httpx (async) | axios (Node.js) |
| Schema Validation | Pydantic v2 | Zod (Node.js) |
| Audit Log | Structured JSON file | SQLite |
| Container | Docker | Docker Compose |

---

## Phần 2: Nguyên Tắc Least Privilege

### 2.1 Quy Tắc Cốt Lõi

1. **Scope per Agent:** Mỗi agent có một danh sách tool riêng biệt. Agent A không thể gọi tool của Agent B trừ khi được cấp chung.
2. **Read trước Write sau:** Agent chỉ được write những entity đã được cấp read.
3. **Field-level control:** Mỗi tool chỉ trả về các field an toàn cho agent đó (ví dụ: VyVy chỉ thấy Lead assigned cho VyVy, không thấy Contact của agent khác).
4. **Không escalation:** Không tool nào escalate lên admin. Không có delete, không có schema modify, không có raw SQL.
5. **Audit mọi thứ:** Mọi lần gọi tool — kể cả read — đều phải ghi log.

### 2.2 Cơ Chế Phân Quyền

Phân quyền được cấu hình qua file `agent_permissions.yaml` hoặc environment variable `MCP_ESPO_AGENT_ROLE`. Khi MCP server khởi động, nó đọc config và chỉ register những tool mà agent hiện tại được phép.

```
Permission Model:
  Agent -> Role -> Tool List -> Entity/Field Scope
```

---

## Phần 3: Agent Scope — Phân Quyền Chi Tiết

### 3.1 NguyenPhuoc (Lead Agent Architect)

**Scope: Full Read + Schema Config + Dashboard**

- Read toàn bộ: Lead, Contact, Opportunity, Campaign, Account
- Write: schema configuration (field labels, enum values — nhưng phải qua tool riêng, KHÔNG raw SQL)
- Dashboard: pipeline_stats, campaign_performance, conversion metrics
- **KHÔNG:** delete record, admin user management, raw SQL, export all

### 3.2 VyVy (Lead Qualifier & Sales)

**Scope: Assigned Lead/Contact + Write Status/Note**

- Read: Lead (chỉ assigned_to = VyVy), Contact (chỉ assigned_to = VyVy), Product catalog (full)
- Write: Lead status update, Lead note, Lead stage change
- **KHÔNG:** read Lead của agent khác, write Contact, delete

### 3.3 NguyenNga (Customer Success)

**Scope: Customer Contact + Activity/Note**

- Read: Contact (scope: Customer — những Contact có trạng thái Customer/Active)
- Write: Activity (Meeting, Call, Email), Note trên Contact
- **KHÔNG:** read Lead/Opportunity (trừ khi được share), write Contact data

### 3.4 AlexHormozi (Strategy Advisor)

**Scope: Aggregate Stats Only — KHÔNG đọc PII**

- Read: pipeline_stats (count by stage, conversion rate), campaign aggregate metrics
- **KHÔNG:** đọc bất kỳ record riêng lẻ nào, không thấy tên/SĐT/email, không write

### 3.5 ThaoTran (Campaign Manager)

**Scope: Campaign Performance**

- Read: Campaign metrics (sent, opened, clicked, replied, converted), Campaign ROI
- **KHÔNG:** read Lead/Contact detail, write campaign config (chỉ NguyenPhuoc)

---

## Phần 4: Danh Sách Tools — Phân Theo Agent

### 4.1 Tool: `lead_search`

```
MCP Definition:
  name: lead_search
  description: "Tìm kiếm Lead theo tiêu chí — scope theo agent gọi"
  parameters:
    query: string (từ khóa tìm trong tên/công ty)
    stage: string (optional — lọc theo stage)
    assigned_to: string (optional — mặc định = agent đang gọi)
  access:
    - VyVy (chỉ assigned_to = VyVy, bắt buộc filter)
    - NguyenPhuoc (full scope, có thể bỏ assigned_to)
  audit: log query params + số kết quả trả về
```

### 4.2 Tool: `lead_get`

```
MCP Definition:
  name: lead_get
  description: "Lấy chi tiết 1 Lead theo ID"
  parameters:
    id: string (Lead ID)
  access:
    - VyVy (chỉ Lead assigned_to = VyVy — trả 403 nếu không đúng)
    - NguyenPhuoc (full scope)
  fields_returned: name, company, email, phone, stage, status, assigned_to, created_at
  audit: log Lead ID + agent
```

### 4.3 Tool: `lead_create`

```
MCP Definition:
  name: lead_create
  description: "Tạo Lead mới"
  parameters:
    data: object { name, company?, email?, phone?, source?, description? }
  access:
    - VyVy (assigned_to tự động set = VyVy)
  validation: name bắt buộc, email format check, phone Vietnam format check
  audit: log toàn bộ data tạo
```

### 4.4 Tool: `lead_update`

```
MCP Definition:
  name: lead_update
  description: "Cập nhật Lead — CHỈ status và note"
  parameters:
    id: string
    data: object { status?, note? }
  access:
    - VyVy (chỉ Lead assigned_to = VyVy)
  field_whitelist: CHỈ status, note — bỏ qua mọi field khác
  audit: log ID + fields đã update + old/new values
```

### 4.5 Tool: `opportunity_list`

```
MCP Definition:
  name: opportunity_list
  description: "Danh sách Opportunity theo stage/assigned_to"
  parameters:
    stage: string (optional)
    assigned_to: string (optional)
  access:
    - VyVy (mặc định filter assigned_to = VyVy)
    - NguyenPhuoc (full scope)
  audit: log filter params + count
```

### 4.6 Tool: `opportunity_get`

```
MCP Definition:
  name: opportunity_get
  description: "Chi tiết 1 Opportunity"
  parameters:
    id: string
  access:
    - VyVy (chỉ Opp assigned_to = VyVy)
    - NguyenPhuoc (full scope)
  fields_returned: name, stage, amount, close_date, contact, lead, assigned_to
  audit: log ID + agent
```

### 4.7 Tool: `contact_get`

```
MCP Definition:
  name: contact_get
  description: "Chi tiết 1 Contact"
  parameters:
    id: string
  access:
    - NguyenNga (chỉ Contact type = Customer)
    - NguyenPhuoc (full scope)
  fields_returned: name, email, phone, type, account, assigned_to
  pii_warning: phone/email mask nếu agent không phải NguyenPhuoc
  audit: log ID + agent
```

### 4.8 Tool: `pipeline_stats`

```
MCP Definition:
  name: pipeline_stats
  description: "Thống kê pipeline — aggregate, không có PII"
  parameters:
    daterange: string (format: "YYYY-MM-DD..YYYY-MM-DD" hoặc "this_month", "last_quarter")
  returns:
    - count_by_stage: { stage: count }
    - total_value_by_stage: { stage: sum_amount }
    - conversion_rate: float (lead -> opportunity -> close)
    - avg_days_to_close: float
  access:
    - NguyenPhuoc (full stats)
    - AlexHormozi (full stats — nhưng không thấy raw record)
  audit: log daterange + agent
```

### 4.9 Tool: `campaign_performance`

```
MCP Definition:
  name: campaign_performance
  description: "Hiệu suất chiến dịch"
  parameters:
    id: string (Campaign ID) hoặc "all" cho tổng hợp
  returns:
    - sent_count, opened_count, clicked_count, replied_count
    - open_rate, click_rate, reply_rate
    - leads_generated, opportunities_created
    - roi (nếu có cost data)
  access:
    - ThaoTran (toàn bộ campaign performance)
    - NguyenPhuoc (toàn bộ)
  audit: log campaign ID + agent
```

---

## Phần 5: Những Thứ KHÔNG CÓ TRONG MCP NÀY

| Hành động bị cấm | Lý do |
|------------------|-------|
| Delete record (Lead/Contact/Opp/...) | Least privilege — xóa = admin action |
| Admin user management | Ngoài scope MCP |
| Schema modify (thêm field/entity) | Chỉ qua EspoCRM Admin UI |
| Raw SQL / arbitrary query | Rủi ro injection + data leak |
| Export all / bulk download | Ngăn mass data exfiltration |
| Create API key / manage auth | Ngoài scope MCP |
| Access audit log của agent khác | Privacy giữa các agent |
| Modify pipeline stage config | Chỉ NguyenPhuoc qua admin UI |

---

## Phần 6: Security Specifications

### 6.1 Authentication

- **API Key per Agent:** Mỗi agent có một API key riêng, truyền qua environment variable `MCP_ESPO_KEY`
- MCP server KHÔNG hardcode key — luôn đọc từ env
- API key gắn với EspoCRM API user có role tương ứng
- Key validation tại startup: MCP server gọi `GET /api/v1/App/user` để verify key hợp lệ

### 6.2 Rate Limiting

- **Mặc định:** 100 requests/phút/agent
- **Configurable:** qua env `MCP_ESPO_RATE_LIMIT`
- Khi vượt ngưỡng: trả về HTTP 429 + Retry-After header
- Rate limit state lưu in-memory (không cần Redis cho MVP)

### 6.3 Audit Log

Format audit log (JSON line per entry):
```json
{
  "timestamp": "2026-06-18T10:30:00+07:00",
  "agent": "VyVy",
  "tool": "lead_search",
  "params": {"query": "Công ty ABC", "stage": "New"},
  "result": "success",
  "rows_returned": 3,
  "duration_ms": 145
}
```

Lưu vào file `audit.log` trong container, rotate hàng ngày.

### 6.4 Input Validation

- **SQL Injection:** KHÔNG có raw SQL — mọi query qua REST API
- **XSS:** Escape mọi output trước khi trả về
- **Parameter tampering:** Validate enum values (stage, status) chặt chẽ
- **Mass assignment:** Whitelist field cho write tools (chỉ status/note)
- **IDOR:** Kiểm tra ownership trước khi trả record

---

## Phần 7: Technical Specifications

### 7.1 Cấu Trúc Thư Mục Dự Án

```
espocrm-mcp-minimal/
├── src/
│   ├── server.py              # MCP server entry point (FastMCP)
│   ├── tools/
│   │   ├── __init__.py
│   │   ├── lead_tools.py      # lead_search, lead_get, lead_create, lead_update
│   │   ├── opportunity_tools.py
│   │   ├── contact_tools.py
│   │   ├── pipeline_tools.py
│   │   └── campaign_tools.py
│   ├── auth/
│   │   ├── __init__.py
│   │   └── permissions.py     # Agent scope resolver
│   ├── client/
│   │   ├── __init__.py
│   │   └── espocrm_client.py  # HTTP client for EspoCRM REST API
│   ├── security/
│   │   ├── __init__.py
│   │   ├── audit.py           # Audit logger
│   │   ├── ratelimit.py       # Rate limiter
│   │   └── validator.py       # Input validator
│   └── config.py              # Config loader (env + agent_permissions.yaml)
├── config/
│   ├── agent_permissions.yaml # Permission matrix
│   └── mcp_config.json        # MCP server configuration
├── tests/
│   ├── test_happy_path.py     # 7 test cases
│   ├── test_permissions.py
│   ├── test_rate_limit.py
│   └── test_injection.py
├── docker/
│   ├── Dockerfile
│   └── docker-compose.yml
├── requirements.txt           # hoặc package.json
├── README.md
└── SKILL.md                   # File này
```

### 7.2 API Flow — Ví Dụ lead_search

```
Agent (VyVy) gọi MCP tool "lead_search"
  → MCP Server nhận request
  → Audit log: ghi nhận agent + params + timestamp
  → Permissions check: VyVy chỉ được search Lead assigned_to = VyVy
    → Auto-inject filter: assigned_to = "VyVy" vào query params
  → Rate limit check: đếm request trong sliding window 1 phút
  → EspoCRM Client: GET /api/v1/Lead?where[0][type]=contains&where[0][attribute]=name&where[0][value]=ABC&where[1][type]=equals&where[1][attribute]=assignedUserId&where[1][value]=vyvy_id
  → Response transform: map EspoCRM response → MCP format
  → Field filter: chỉ trả field an toàn cho VyVy
  → Audit log: ghi kết quả + duration
  → Return JSON-RPC response
```

### 7.3 Environment Variables

| Variable | Required | Default | Mô tả |
|----------|----------|---------|-------|
| `MCP_ESPO_KEY` | YES | — | API key cho EspoCRM |
| `MCP_ESPO_BASE_URL` | YES | — | `https://crm.dinhvanhung.com/api/v1` |
| `MCP_ESPO_AGENT_ROLE` | YES | — | Role của agent (vyvy|nguyenphuoc|nguyennga|alexhormozi|thaotran) |
| `MCP_ESPO_RATE_LIMIT` | NO | 100 | Max requests/phút |
| `MCP_ESPO_AUDIT_LOG` | NO | ./audit.log | Đường dẫn audit log |
| `MCP_ESPO_TIMEOUT` | NO | 30 | HTTP timeout (giây) |

---

## Phần 8: Test Cases (7 Tests)

### Test 1: Happy Path — VyVy search Lead
```
GIVEN: VyVy có 5 Lead assigned
WHEN: VyVy gọi lead_search(query="ABC", stage="New")
THEN: Trả về danh sách Lead chứa "ABC" ở stage "New" VÀ assigned_to = VyVy
      Audit log ghi nhận call thành công
```

### Test 2: Permission — VyVy đọc Lead của NguyenPhuoc
```
GIVEN: Lead ID "xyz" assigned_to = NguyenPhuoc
WHEN: VyVy gọi lead_get(id="xyz")
THEN: Trả về 403 Forbidden — "Lead không thuộc scope của bạn"
      Audit log ghi nhận attempt bị chặn
```

### Test 3: Permission — AlexHormozi gọi lead_search
```
GIVEN: AlexHormozi có role "strategy_advisor" (chỉ aggregate)
WHEN: AlexHormozi gọi lead_search(query="ABC")
THEN: Trả về 403 — "Tool lead_search không khả dụng cho role của bạn"
```

### Test 4: Rate Limit
```
GIVEN: Rate limit = 100 req/phút
WHEN: Agent gọi 101 requests trong 60 giây
THEN: Request thứ 101 trả về 429 + Retry-After
      Audit log ghi nhận rate limit hit
```

### Test 5: Input Validation — SQL Injection Attempt
```
GIVEN: Attacker gửi query="'; DROP TABLE lead; --"
WHEN: MCP server xử lý input
THEN: Input được escape/sanitize trước khi gửi đến EspoCRM API
      EspoCRM API tự bảo vệ chống injection
      Không có data loss
```

### Test 6: Field Whitelist — VyVy update Lead field ngoài scope
```
GIVEN: VyVy gọi lead_update(id="abc", data={status: "Contacted", company: "Hacked Corp"})
WHEN: MCP server xử lý update
THEN: Chỉ field "status" được apply — field "company" bị bỏ qua
      Lead được update với status "Contacted", company giữ nguyên
```

### Test 7: Audit Log Completeness
```
GIVEN: 3 agent khác nhau gọi tool trong 1 phiên
WHEN: Sau phiên, kiểm tra audit.log
THEN: Mọi call (thành công + bị chặn) đều có trong log
      Log chứa: timestamp, agent, tool, params, result, rows_returned
```

---

## Phần 9: Deployment

### 9.1 Docker Container

```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY src/ ./src/
COPY config/ ./config/
EXPOSE 8080
CMD ["python", "-m", "src.server"]
```

### 9.2 Port & Reverse Proxy

- MCP server listen trên port **8080** (hoặc config qua env `MCP_PORT`)
- **Caddy** reverse proxy: `mcp-espocrm.dinhvanhung.com` → container:8080
- HTTPS bắt buộc — Caddy tự động provision TLS certificate
- Internal network: container trong cùng Docker network với Hermes Agent

### 9.3 docker-compose.yml (tối thiểu)

```yaml
services:
  espocrm-mcp:
    build: ./docker
    ports:
      - "127.0.0.1:8080:8080"
    environment:
      - MCP_ESPO_KEY=${MCP_ESPO_KEY}
      - MCP_ESPO_BASE_URL=https://crm.dinhvanhung.com/api/v1
      - MCP_ESPO_AGENT_ROLE=${MCP_ESPO_AGENT_ROLE}
    volumes:
      - ./audit.log:/app/audit.log
    restart: unless-stopped
```

---

## Phần 10: Checklist Bàn Giao

Trước khi bàn giao cho NguyenPhuoc, NguyenLinh phải xác nhận:

- [ ] **Đủ tools:** 9 tools (lead_search, lead_get, lead_create, lead_update, opportunity_list, opportunity_get, contact_get, pipeline_stats, campaign_performance) đã implement
- [ ] **Least privilege:** Mỗi agent chỉ thấy tool trong scope của mình — test với tất cả 5 agent roles
- [ ] **Audit log:** Mọi call đều ghi log — kiểm tra audit.log sau test suite
- [ ] **Rate limit:** 100 req/phút hoạt động đúng — test vượt ngưỡng
- [ ] **Input validation:** SQL injection + XSS + parameter tampering test passed
- [ ] **Test pass:** 7/7 test cases passed
- [ ] **Docker:** Container build thành công, chạy ổn định
- [ ] **Caddy proxy:** Caddy config đúng, HTTPS hoạt động
- [ ] **Documentation:** README.md hướng dẫn deploy + usage
- [ ] **Không hardcode:** Mọi secret (API key, URL) từ env variable
- [ ] **Error handling:** Lỗi EspoCRM API trả về message rõ ràng, không leak stack trace
- [ ] **Logging level:** INFO cho production, DEBUG cho development (qua env `LOG_LEVEL`)

---

## Phần 11: Các Mốc Bàn Giao

| Mốc | Nội dung | Timeline |
|-----|----------|----------|
| M1 | Scaffold project + EspoCRM client kết nối thành công | Ngày 1-2 |
| M2 | Implement 9 tools + permission matrix | Ngày 3-5 |
| M3 | Security: audit log + rate limit + input validation | Ngày 6-7 |
| M4 | 7 test cases + Docker + Caddy deploy | Ngày 8-9 |
| M5 | Bàn giao + demo cho NguyenPhuoc | Ngày 10 |

---

## Phần 12: Ghi Chú Cho NguyenLinh

1. **Hỏi NguyenPhuoc khi không rõ:** Scope agent, field mapping EspoCRM, logic permission nào chưa cụ thể — đừng tự suy đoán.
2. **Test trước khi bàn giao:** Chạy đủ 7 test cases trong môi trường Docker giống production.
3. **Code review:** NguyenPhuoc sẽ review code trước khi merge vào Hermes Agent.
4. **Tài liệu tham khảo:**
   - EspoCRM REST API: `https://docs.espocrm.com/api/`
   - FastMCP: `https://github.com/jlowin/fastmcp`
   - MCP Specification: `https://modelcontextprotocol.io/`
5. **Cơ sở dữ liệu EspoCRM:** Schema chi tiết lấy từ `crm_schema` input — NguyenPhuoc sẽ cung cấp.
6. **Agent permissions:** File `agent_permissions.yaml` chi tiết lấy từ `agent_permissions` input.

---

*SPEC version: 1.0.0-dev — Cập nhật lần cuối: 2026-06-18 bởi NguyenPhuoc*
*Người thực hiện: NguyenLinh — Mọi thắc mắc liên hệ NguyenPhuoc qua Hermes Agent channel*
