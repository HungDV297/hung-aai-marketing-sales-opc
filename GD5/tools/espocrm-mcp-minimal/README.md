# espocrm-mcp-minimal

Staging-only MCP server for EspoCRM GD5. Uses EspoCRM REST API and `X-Api-Key`.

## Safety

Not implemented: delete, bulk export/delete, user/team/permission management, raw SQL, shell, arbitrary code. Write tools refuse non-staging/non-local base URLs.

## Env

- `ESPOCRM_BASE_URL` default `http://127.0.0.1:8082`
- `ESPOCRM_API_KEY` required
- `MCP_AGENT_ID` default `nguyenphuoc`
- `MCP_AUDIT_LOG` default `/var/log/espocrm-mcp-minimal/audit.jsonl`

## Run

```bash
cd /root/NhanVien/LinhAn/PhongMarketingSales/GD5/tools/espocrm-mcp-minimal
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
set -a; . /root/.hermes/espocrm-staging-api.env; set +a
ESPOCRM_BASE_URL=http://127.0.0.1:8082 python server.py
```
