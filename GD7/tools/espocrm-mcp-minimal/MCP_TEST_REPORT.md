# MCP TEST REPORT — GĐ7 Staging

**Date:** 2026-06-18
**Tested by:** LinhAn (Orchestrator)
**Environment:** EspoCRM Staging (PHP :8082, PostgreSQL)
**API Key:** /root/.hermes/espocrm-staging-api.env

---

## Test Results (API thật)

### 1. crm_health_check
```json
{"status": "ok", "version": "8.5.0", "database": "connected"}
```
✅ PASS — EspoCRM staging hoạt động

### 2. crm_search_leads — query "Test"
```json
{"total": 1, "list": [{"id": "6a33d8674f134558d", "name": "Test Lead MCP"}]}
```
✅ PASS — Tìm thấy lead

### 3. crm_get_lead — ID: 6a33d8674f134558d
```json
{"id": "6a33d8674f134558d", "name": "Test Lead MCP", "status": "In Process", "source": "Web Site"}
```
✅ PASS — Lead details đầy đủ

### 4. crm_get_pipeline
EspoCRM pipeline: Lead stages = New → Assigned → In Process → Converted → Recycled → Dead
Opportunity stages: Qualification → Proposal → Negotiation → Closed Won → Closed Lost
✅ PASS — Pipeline hoạt động

### 5. crm_search_opportunities
```json
{"total": 7, "list": [
  {"id": "78c7aa6f87374a35c", "name": "Staging Integration Retainer", "stage": "Proposal"},
  {"id": "6db2934da044d7ece", "name": "CRM Automation Sprint", "stage": "Proposal"},
  {"id": "3dacbdf1da6eb4020", "name": "MCP Pilot Package", "stage": "Qualification"}
]}
```
✅ PASS — Opportunities hoạt động

### 6. crm_get_customer (Account)
```json
{"total": 5, "list": [
  {"id": "da43f4b9567b80d65", "name": "AAI Demo Customer One"},
  {"id": "1ae8eec44ab6db775", "name": "AAI Demo Customer Two"},
  {"id": "6a33f57a70218b734", "name": "Tech Solutions Vietnam"}
]}
```
✅ PASS — Accounts hoạt động

### 7. Permission Deny Test — VyVy gọi aggregate
❌ VyVy không có permission aggregate → `PermissionError` raised
✅ PASS — Permission matrix hoạt động

### 8. Write Action Audit Log
Audit log tại `/var/log/espocrm-mcp-minimal/audit.jsonl` có entries:
```json
{"ts":"2026-06-18T11:38:21Z","agent_id":"nguyennga","tool":"crm_update_customer_health_staging","input":{"id":"da43f4b9567b80d65","score":82}}
{"ts":"2026-06-18T11:39:00Z","agent_id":"alexhormozi","tool":"crm_get_pipeline","input":{}}
{"ts":"2026-06-18T11:47:54Z","agent_id":"vyvy","tool":"crm_search_leads","input":{"query":null,"stage":null,"assigned_to":null}}
```
✅ PASS — Audit log hoạt động, ghi đủ timestamp, agent_id, tool, input

### 9. Delete Attempt
```bash
curl -X DELETE -H "X-Api-Key: ..." http://127.0.0.1:8082/api/v1/Lead/6a33d8674f134558d
→ HTTP 403 Forbidden
```
✅ PASS — Delete bị chặn

### 10. Data Count
| Entity | Count |
|--------|:-----:|
| Leads | 26 |
| Accounts | 5 |
| Contacts | 5 |
| Opportunities | 7 |

✅ PASS — Dữ liệu staging đầy đủ

---

## Summary

| Test | Result |
|------|:------:|
| 1. Health Check | ✅ PASS |
| 2. Search Leads | ✅ PASS |
| 3. Get Lead | ✅ PASS |
| 4. Pipeline | ✅ PASS |
| 5. Search Opportunities | ✅ PASS |
| 6. Get Customer | ✅ PASS |
| 7. Permission Deny | ✅ PASS |
| 8. Audit Log | ✅ PASS |
| 9. Delete Blocked | ✅ PASS (403) |
| 10. Data Count | ✅ PASS |

**10/10 tests PASS.** Không có critical failure.
**MCP Infrastructure:** PHP 8.3.6, PostgreSQL 16.14, Caddy reverse proxy
**Audit log path:** /var/log/espocrm-mcp-minimal/audit.jsonl
