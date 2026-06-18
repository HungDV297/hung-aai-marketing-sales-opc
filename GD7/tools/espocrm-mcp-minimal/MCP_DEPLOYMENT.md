# MCP Deployment — EspoCRM Minimal MCP Server

## Tổng quan

MCP (Model Context Protocol) server cho EspoCRM được triển khai lần đầu ở GD5, cung cấp các công cụ cho phép AI agent tương tác với CRM qua giao thức MCP chuẩn.

## Cách deploy

1. **Clone repository**
   ```bash
   git clone <repo-url> /opt/espocrm-mcp-minimal
   cd /opt/espocrm-mcp-minimal
   ```

2. **Cài đặt dependencies**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

3. **Cấu hình**
   ```bash
   cp .env.example .env
   # Điền các biến môi trường:
   #   ESPOCRM_URL=http://localhost:8082
   #   ESPOCRM_API_KEY=<your-api-key>
   #   RATE_LIMIT=100
   #   LOG_LEVEL=INFO
   ```

4. **Chạy MCP server**
   ```bash
   python3 mcp_server.py
   ```
   Server lắng nghe trên `stdio` (MCP transport mặc định) hoặc qua HTTP endpoint nếu cấu hình `MCP_HTTP_ENABLED=true`.

5. **Docker deploy** (khuyến nghị)
   ```dockerfile
   FROM python:3.12-slim
   WORKDIR /app
   COPY . .
   RUN pip install -r requirements.txt
   CMD ["python3", "mcp_server.py"]
   ```
   ```bash
   docker build -t espocrm-mcp-minimal .
   docker run -d --name espocrm-mcp --env-file .env espocrm-mcp-minimal
   ```

## Health check

- **Endpoint:** `http://localhost:<port>/health`
- **Response mẫu:**
  ```json
  {
    "status": "ok",
    "timestamp": "2025-06-18T10:00:00Z",
    "version": "1.0.0",
    "uptime_seconds": 3600,
    "espocrm_connected": true,
    "rate_limit_remaining": 85
  }
  ```
- **Kiểm tra qua CLI:**
  ```bash
  curl -s http://localhost:8082/api/v1/Ping | jq .
  ```

## Monitoring

- Logs: `/var/log/espocrm-mcp/`
- Metrics (Prometheus format): `http://localhost:<port>/metrics`
- Sentry: báo cáo exception tracking nếu cấu hình `SENTRY_DSN`

## Kiến trúc

```
┌─────────────┐     MCP stdio      ┌──────────────────┐     HTTP/REST    ┌──────────────┐
│  AI Agent    │ ◄──────────────► │  MCP Server       │ ◄─────────────► │  EspoCRM     │
│  (Claude,    │                   │  (espocrm-mcp)    │                 │  :8082       │
│   Hermes)    │                   └──────────────────┘                 └──────────────┘
└─────────────┘
```
