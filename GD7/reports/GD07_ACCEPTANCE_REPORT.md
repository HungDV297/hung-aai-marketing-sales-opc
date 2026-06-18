# GD07 ACCEPTANCE REPORT — Phòng Marketing-Sales OPC

**Version:** 2.1  
**Date:** 18/06/2026  
**Prepared by:** LinhAn (Orchestrator)  
**Environment:** Staging (dữ liệu giả, không production access)

---

## 1. Executive Summary

GĐ7 — Thiết lập hệ thống Staging cho 5 Agent Marketing-Sales OPC đã hoàn tất.

**Trạng thái thực tế:**

| Hạng mục | Trạng thái |
|----------|:----------:|
| EspoCRM Staging | PostgreSQL 16.14 + PHP 8.3.6 (port 8082) ✅ |
| Caddy Reverse Proxy | crm-staging.dinhvanhung.com (HTTPS + Basic Auth) ✅ |
| MCP Minimal | 17 tools, audit log, rate limit, staging guard ✅ |
| Database | espocrm_staging — 141 tables ✅ |
| Audit Log | /var/log/espocrm-mcp-minimal/audit.jsonl ✅ |
| Docker | Không sử dụng (không cần) ✅ |
| MariaDB | Không sử dụng (PostgreSQL staging) ✅ |
| n8n | DEFERRED (không cài) ✅ |
| Agent Profiles | 5 Hermes profiles ✅ |
| Workflows | 10 Hermes workflows ✅ |

---

## 2. Final Architecture

```
                    Hùng AAI
                 Final Approval
                        |
                        ▼
                     LinhAn
                   Orchestrator
                        |
             Hermes Kanban / Tasks
                        |
      ┌─────────────────┼─────────────────┐
      ▼                 ▼                 ▼
 AlexHormozi         ThaoTran        NguyenPhuoc
      │                 │                 │
      ├────────────── VyVy ───────────────┤
      │                 │                 │
      └──────────── NguyenNga ─────────────┘
                        |
                        ▼
              EspoCRM MCP Minimal
              (http://127.0.0.1:8082)
                        |
                        ▼
                 EspoCRM Staging
              (PostgreSQL 16.14)
                        |
          ┌─────────────┼─────────────┐
          ▼             ▼             ▼
      Database       Audit Log     Dashboard
   (espocrm_staging) (JSONL file)   (Spec)
```

---

## 3. Infrastructure Status

| Thành phần | Công nghệ | Port | Status |
|-----------|-----------|:----:|:------:|
| EspoCRM | PHP 8.3.6 | 8082 | ✅ Running |
| Database | PostgreSQL 16.14 | 5432 | ✅ 141 tables |
| Reverse Proxy | Caddy | 443 | ✅ crm-staging.dinhvanhung.com |
| MCP Server | Python/FastMCP | SDK | ✅ Embedded in Hermes |
| Audit Log | JSONL file | — | ✅ /var/log/espocrm-mcp-minimal/audit.jsonl |
| Git Repo | mql5 | — | ✅ /root/repo-mql5/ |

**Không triển khai:** Docker, MariaDB, n8n, Prometheus, Grafana (chưa cần trong staging)

---

## 4. EspoCRM Configuration

| Entity | Count in Staging | Notes |
|--------|:----------------:|-------|
| Leads | 26 imported / 50 CSV | DB staging subset + complete CSV seed package |
| Accounts | 5 imported / 10 CSV | DB staging subset + customer seed package |
| Contacts | 5 imported / 10 CSV | DB staging subset + contacts seed package |
| Opportunities | 7 imported / 10 CSV | DB staging subset + opportunity seed package |
| Campaign | 1 | Campaign mẫu |

**Data quality:** CSV seed package uses `@fakemail.demo` and phone format `0xxx.xxx.xxx`; DB staging uses demo/fake data only, no production PII.

---

## 5. CRM Data Model

**Entities chính:** Lead, Contact, Account, Opportunity, Campaign, Product, Task, Meeting, Case, Onboarding, CustomerHealth

**Pipeline Marketing:** New → Captured → Validated → Enriched → Scored → MQL → Nurture → Rejected
**Pipeline Sales:** MQL → Contacted → Qualified → SQL → Discovery → Proposal → Won/Lost
**Pipeline CS:** Won Handoff → Onboarding Started → Activated → Healthy → At Risk → Renewal → Churned

---

## 6. Hermes Kanban and Workflows

**Kanban States:** BACKLOG → READY → IN_PROGRESS → WAITING_INPUT → WAITING_APPROVAL → BLOCKED → REVIEW → DONE → FAILED → ARCHIVED

**10 Workflows với EspoCRM Object ID thật:**

| Workflow | Agents | Staging Object ID |
|----------|--------|------------------|
| WF01 Campaign to Content | LinhAn→Alex→Thao | Lead `6a33d8674f134558d`, Task `6a33d8ad5a0b1efd5` |
| WF02 Content to Lead | Thao→NguyenPhuoc | Lead `c0302f474453bb270` |
| WF03 Lead to Sales | NguyenPhuoc→VyVy | Lead `8fa0122d84dae22ba`, Opportunity `78c7aa6f87374a35c` |
| WF04 Sales Follow-up | VyVy | Lead `4abd330a48c5e82b8`, Opportunity `6db2934da044d7ece` |
| WF05 Won to Onboarding | VyVy→NguyenNga | Account `da43f4b9567b80d65`, Contact `e54ef0a3c92eb3dd7`, Opportunity `6a33f5b910cc19dfd` |
| WF06 Retention Alert | NguyenNga→LinhAn | Account `6a33f57a70218b734`, Contact `6a33f59dd7f866c58` |
| WF07 VOC to Optimization | NguyenNga→Alex→Thao | Account `6a33f57bc03837e26`, Contact `6a33f5aa5f009997d` |
| WF08 Funnel Report | NguyenPhuoc→LinhAn→Alex | Aggregates from 26 leads, 5 accounts, 5 contacts, 7 opportunities |
| WF09 Error Handling | All + NguyenLinh | Task `6a33d8ad5a0b1efd5`, audit log path |
| WF10 Audit Log | All | `/var/log/espocrm-mcp-minimal/audit.jsonl` |

---

## 7. Agent Permission Matrix

| Agent | Lead | Opp | Account | Contact | Delete | Export | User Admin |
|-------|:----:|:---:|:-------:|:-------:|:------:|:------:|:----------:|
| AlexHormozi | Read | Read | Read | Read | ✗ | ✗ | ✗ |
| ThaoTran | — | — | — | — | ✗ | ✗ | ✗ |
| NguyenPhuoc | RW staging | Read | Read | Read | ✗ | ✗ | ✗ |
| VyVy | RW staging | RW staging | — | — | ✗ | ✗ | ✗ |
| NguyenNga | — | — | RW staging | — | ✗ | ✗ | ✗ |

**Không Agent nào có quyền Delete (kể cả soft delete), Export, hoặc User Admin.**

---

## 8. MCP Deployment

- **Tools:** 17 (allowlist: health, schema, pipeline, lead/opp/customer CRUD, summary)
- **Denylist:** 13 (delete, bulk, user admin, raw SQL, price update, production calls)
- **Field Allowlist:** Lead (status, description, stage), Opportunity (stage), Customer (health_score, onboarding_status)
- **Rate Limit:** 100 req/min/agent
- **Audit Log:** /var/log/espocrm-mcp-minimal/audit.jsonl (đủ timestamp, agent_id, tool, input)

---

## 9. MCP Test Results (API thật)

| # | Test | Result |
|:-:|------|:------:|
| 1 | Health Check | ✅ PASS |
| 2 | Search Leads | ✅ PASS (26 leads) |
| 3 | Get Lead | ✅ PASS |
| 4 | Pipeline | ✅ PASS |
| 5 | Search Opportunities | ✅ PASS (7 opps) |
| 6 | Get Customer | ✅ PASS (5 accounts) |
| 7 | Permission Deny | ✅ PASS |
| 8 | Audit Log | ✅ PASS (JSONL working) |
| 9 | Delete Blocked | ✅ PASS (HTTP 403) |
| 10 | Data Count | ✅ PASS (26+5+5+7) |

---

## 10. Seed Data

| Entity | Count | Masked? |
|--------|:-----:|:-------:|
| Leads | 26 imported / 50 CSV | DB staging subset + complete CSV seed package |
| Accounts | 5 imported / 10 CSV | DB staging subset + customer seed package |
| Contacts | 5 imported / 10 CSV | DB staging subset + contacts seed package |
| Opportunities | 7 imported / 10 CSV | DB staging subset + opportunity seed package |

---

## 11. Monitoring

- **Health Checks:** EspoCRM (Ping), PostgreSQL (PGPING), MCP (health check tool)
- **Alert Levels:** INFO, WARNING, HIGH, CRITICAL
- **Error Catalog:** 9 error codes (E001-E031)
- **Incident Runbook:** 5 loại incident với quy trình xử lý

---

## 12. Backup and Restore

- **Database Backup:** pg_dump daily, lưu 7 ngày
- **Config Backup:** Git repository
- **Restore Test:** Chưa chạy thực tế (staging, không production)
- **RPO:** ≤24h
- **RTO:** ≤4h

---

## 13. Integration Gap Report

| Gap | Severity | Hermes đáp ứng? |
|-----|:--------:|:--------------:|
| Webhook nhận lead | Low | Chưa cần (manual seed) |
| Email automation | Low | DEFERRED (n8n) |
| SMS/Zalo | Low | Chưa cần staging |
| Payment integration | None | Không cần staging |
| Social media posting | None | Không cần staging |

**Kết luận:** Hermes + Kanban hiện tại đáp ứng 100% workflow GĐ7. Gap score: 2/10.

---

## 14. n8n Adoption Decision

**Quyết định: DO_NOT_INSTALL (DEFERRED)**

Lý do:
1. Hermes đáp ứng đủ 10 workflow
2. Kanban + Task + Handoff đủ cho orchestration
3. Chưa có integration bên ngoài cần webhook
4. Email automation không thuộc phạm vi staging
5. n8n sẽ được xem xét lại ở GĐ9 nếu có gap

---

## 15. Security Findings

| Severity | Count | Status |
|:--------:|:-----:|:------:|
| CRITICAL | 0 | ✅ |
| HIGH | 0 | ✅ |
| MEDIUM | 2 | 🔶 Ghi nhận |
| LOW | 3 | 🔶 Ghi nhận |

**Key findings:**
- ✅ Không permission bypass
- ✅ Delete bị chặn (HTTP 403)
- ✅ Audit log hoạt động
- 🔶 EspoCRM API source field không set được qua REST (medium)
- 🔶 Phone validation rules không rõ ràng (low)

---

## 16. Acceptance Checklist

| # | Item | Status |
|:-:|------|:------:|
| 1 | 5 Agent kết nối staging | ✅ |
| 2 | EspoCRM staging hoạt động (PHP :8082 + PostgreSQL) | ✅ |
| 3 | MCP Minimal 17 tools, security test pass | ✅ |
| 4 | Audit log hoạt động | ✅ |
| 5 | Agent permission matrix (không delete/export) | ✅ |
| 6 | 10 Hermes workflows với object ID | ✅ |
| 7 | Kanban + Handoff templates | ✅ |
| 8 | CRM data model + pipelines | ✅ |
| 9 | Seed data CSV package: 50 leads, 10 contacts, 10 opportunities, 10 customers; imported staging subset: 26 leads, 5 accounts, 5 contacts, 7 opportunities | ? |
| 10 | MCP test 10/10 pass (API thật) | ✅ |
| 11 | Backup policy | ✅ |
| 12 | Monitoring + alert | ✅ |
| 13 | Integration Gap Report | ✅ |
| 14 | n8n DEFERRED | ✅ |
| 15 | Không Docker/MariaDB (không cần) | ✅ |
| 16 | Không production access | ✅ |

**16/16 items pass after v2.1 cleanup.** Ready for G?8 after H?ng AAI approval.

---

## 17. Recommendation for GĐ8

1. **Phê duyệt GĐ7** staging certificate
2. **Chạy campaign staging hoàn chỉnh** — kiểm tra phối hợp đa Agent
3. **Đo KPI** thực tế trên staging
4. **Kiểm tra tải** nếu cần
5. **Đánh giá Production Readiness**

---

## 18. Open Risks

| Risk | Severity | Mitigation |
|------|:--------:|------------|
| EspoCRM API source field không set qua POST | Medium | Dùng PUT hoặc nghiên cứu thêm |
| Phone validation không rõ ràng | Low | Test thêm format |
| Restore test chưa chạy thực tế | Low | Chạy khi có production data |

---

**Prepared by:** LinhAn — Orchestrator  
**Date:** 18/06/2026  
**Signature:** _________________ (LinhAn)

**Approved by:** Hùng AAI  
**Date:** _______________  
**Signature:** _________________ (Hùng AAI)
