# GD05 EspoCRM Staging + MCP Minimal Handoff

Generated: 2026-06-18 ICT

## Completed

- EspoCRM staging installed at `/var/www/espocrm-staging`.
- PostgreSQL database `espocrm_staging` rebuilt successfully: 141 tables.
- Fixed config loading issue: `data/config-internal.php` had an empty `database` block overriding `data/config.php`.
- Staging fake data created:
  - 5 original fake leads + 1 MCP smoke-test lead.
  - 2 fake customer accounts.
  - 2 fake contacts.
  - 3 fake opportunities.
- API user `mcp_staging` created with API key stored outside source at `/root/.hermes/espocrm-staging-api.env` (`0600`).
- MCP implementation created at `/root/NhanVien/LinhAn/PhongMarketingSales/GD5/tools/espocrm-mcp-minimal`.

## MCP Tools

17 tools exposed:

- `crm_health_check`
- `crm_get_schema`
- `crm_get_pipeline`
- `crm_search_leads`
- `crm_get_lead`
- `crm_create_test_lead`
- `crm_update_test_lead`
- `crm_add_lead_note`
- `crm_set_next_action`
- `crm_search_opportunities`
- `crm_get_opportunity`
- `crm_update_opportunity_stage_staging`
- `crm_get_customer`
- `crm_update_onboarding_status_staging`
- `crm_update_customer_health_staging`
- `crm_get_pipeline_summary`
- `crm_get_data_quality_summary`

## Security

- Staging-only write guard: write tools refuse non-staging/non-local base URLs.
- Forbidden operations are not implemented: delete, bulk export/delete, user/team/permission management, raw SQL, arbitrary code.
- Agent permission matrix implemented in `server.py`.
- Audit log: `/var/log/espocrm-mcp-minimal/audit.jsonl`.
- Rate limit: `100 req/min/agent`.
- Secrets are not stored in MCP source.

## Validation

- FastMCP client listed 17 tools.
- `crm_health_check`: OK.
- `crm_search_leads`: OK, saw staging leads.
- Permission deny test: VyVy cannot use aggregate pipeline tool.
- Functional staging write flow passed:
  - create test lead
  - update lead status
  - add lead note
  - create next-action task
  - update opportunity stage
  - update customer health marker

## Files

- Server: `server.py`
- Requirements: `requirements.txt`
- Docker: `Dockerfile`, `docker-compose.yml`
- Smoke test: `smoke_test.py`
- API env: `/root/.hermes/espocrm-staging-api.env`

## Notes

- Caddy currently protects `crm-staging.dinhvanhung.com` with Basic Auth and proxies PHP-FPM.
- `docker-compose.yml` is prepared. Actual remote MCP exposure behind Caddy should be wired only after deciding HTTP/SSE transport and auth boundary.
