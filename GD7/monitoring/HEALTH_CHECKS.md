# Health Checks — Kiểm tra sức khoẻ hệ thống

## 1. EspoCRM Health Check

**Endpoint:** `http://localhost:8082/api/v1/Ping`

**Phương thức:** GET

**Tần suất:** Mỗi 30 giây

**Response mong đợi:**
```json
{
  "ping": "pong",
  "version": "7.3.0",
  "time": "2025-06-18T10:00:00Z"
}
```

**Kiểm tra bằng curl:**
```bash
curl -s -o /dev/null -w "%{http_code}" http://localhost:8082/api/v1/Ping
# Expected: 200
```

**Ngưỡng cảnh báo:**
- WARNING: Response time > 2s
- HIGH: HTTP status != 200
- CRITICAL: 3 lần thất bại liên tiếp

---

## 2. Database Health Check

**Phương thức:** Kết nối PostgreSQL qua MCP

**Tần suất:** Mỗi 60 giây

**Các chỉ số kiểm tra:**
| Chỉ số                  | Ngưỡng WARNING | Ngưỡng CRITICAL |
|--------------------------|----------------|------------------|
| Kết nối DB               | -              | Mất kết nối      |
| Số connection active     | > 50           | > 80             |
| Query response time      | > 1s           | > 3s             |
| Disk usage               | > 80%          | > 95%            |
| Replication lag (nếu có) | > 5s           | > 30s            |

**Kiểm tra:**
```bash
pg_isready -h localhost -p 5432 -U espocrm
```

---

## 3. MCP Server Health Check

**Endpoint (HTTP mode):** `http://localhost:<port>/health`

**Phương thức:** GET

**Tần suất:** Mỗi 15 giây

**Response mong đợi:**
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

**Kiểm tra bằng script:**
```bash
#!/bin/bash
# health_check.sh
MCP_PORT=${MCP_PORT:-8085}
curl -s "http://localhost:${MCP_PORT}/health" | python3 -c "
import sys, json
data = json.load(sys.stdin)
if data.get('status') != 'ok':
    print('CRITICAL - MCP status:', data.get('status'))
    sys.exit(2)
if not data.get('espocrm_connected'):
    print('HIGH - EspoCRM disconnected from MCP')
    sys.exit(1)
print('OK - MCP healthy, uptime:', data.get('uptime_seconds'), 's')
"
```

---

## 4. Tổng thể Dashboard

| Thành phần      | Status | Last Check | Response Time |
|-----------------|--------|------------|---------------|
| EspoCRM API     | ✅     | 10:00:00   | 0.3s          |
| PostgreSQL DB   | ✅     | 10:00:00   | 0.05s         |
| MCP Server      | ✅     | 10:00:00   | 0.1s          |
| Staging DB      | ✅     | 10:00:00   | 0.05s         |
