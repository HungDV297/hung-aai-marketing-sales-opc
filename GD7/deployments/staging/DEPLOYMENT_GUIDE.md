# -*- coding: utf-8 -*-

# HƯỚNG DẪN TRIỂN KHAI — DEPLOYMENT GUIDE
# EspoCRM Staging — Marketing & Sales OPC

> **Phiên bản:** 1.0
> **Ngày tạo:** 18/06/2026
> **Môi trường:** Staging
> **Domain:** https://crm-staging.dinhvanhung.com
> **Chịu trách nhiệm:** LinhAn (Orchestrator) — NguyenLinh (Tech Lead)

---

## 1. Tổng quan kiến trúc

### 1.1 Sơ đồ kiến trúc

```
                                  Internet
                                      │
                                      ▼
                        ┌─────────────────────────┐
                        │   Caddy Reverse Proxy    │
                        │  crm-staging.dinhvanhung │
                        │   + Basic Auth (admin)   │
                        └──────────┬──────────────┘
                                   │ proxy :8082
                                   ▼
                      ┌───────────────────────┐
                      │   PHP Built-in Server  │
                      │   127.0.0.1:8082       │
                      │   EspoCRM Application  │
                      └───────────┬───────────┘
                                  │
                                  ▼
                      ┌───────────────────────┐
                      │   PostgreSQL 16        │
                      │   Database:            │
                      │   espocrm_staging      │
                      └───────────────────────┘

           ┌────────────────────────────────────────────┐
           │          Hermes Agent Ecosystem            │
           │   ├── MCP Minimal (GD5/tools/)             │
           │   ├── 5 Agent Profiles                     │
           │   └── API key: ~/.hermes/espocrm-staging-  │
           │       api.env                               │
           └────────────────────────────────────────────┘
```

### 1.2 Thành phần chính

| Thành phần          | Chi tiết                                            |
|---------------------|-----------------------------------------------------|
| **PHP Server**      | PHP built-in server chạy port `8082`, internal only |
| **PostgreSQL**      | Database `espocrm_staging`, user `espocrm`          |
| **Caddy**           | Reverse proxy HTTPS, Basic Auth, domain             |
| **MCP Minimal**     | `/root/NhanVien/LinhAn/PhongMarketingSales/GD5/tools/espocrm-mcp-minimal/` |
| **API Key**         | File `/root/.hermes/espocrm-staging-api.env`        |
| **Domain**          | `crm-staging.dinhvanhung.com`                       |
| **Basic Auth**      | Username: `admin`                                   |

### 1.3 Luồng request

```
Client HTTPS Request
    → Caddy (Terminate TLS, Basic Auth)
    → Reverse proxy đến 127.0.0.1:8082
    → PHP Server xử lý logic EspoCRM
    → PostgreSQL truy vấn dữ liệu
    → Response ngược về client
```

---

## 2. Thông tin kết nối

### 2.1 Ứng dụng

| Tham số              | Giá trị                                   |
|----------------------|-------------------------------------------|
| URL truy cập         | https://crm-staging.dinhvanhung.com       |
| URL nội bộ           | http://127.0.0.1:8082                     |
| PHP Server port      | 8082                                      |
| Basic Auth user      | admin                                     |
| Basic Auth password  | (xem secret management bên dưới)          |

### 2.2 Database

| Tham số              | Giá trị                                   |
|----------------------|-------------------------------------------|
| Database             | espocrm_staging                           |
| User                 | espocrm                                   |
| Host                 | localhost                                 |
| Port                 | 5432                                      |
| Backup tool          | pg_dump                                   |

### 2.3 EspoCRM MCP Minimal

| Tham số                    | Giá trị                                                               |
|----------------------------|-----------------------------------------------------------------------|
| Đường dẫn                  | `GD5/tools/espocrm-mcp-minimal/`                                     |
| File cấu hình MCP          | `MCP_DEPLOYMENT.md` (trong thư mục MCP)                              |
| ESPOCRM_BASE_URL           | http://127.0.0.1:8082                                                 |
| ESPOCRM_API_KEY            | (xem file secret)                                                     |
| File API key               | `/root/.hermes/espocrm-staging-api.env`                               |

---

## 3. Quy trình khởi động

### 3.1 Khởi động PHP Server

```bash
# Kiểm tra PHP đã cài
php -v

# Khởi động PHP built-in server (nếu chưa chạy)
cd /path/to/espocrm
php -S 127.0.0.1:8082 -t . > /var/log/espocrm/php-server.log 2>&1 &

# Kiểm tra
curl -s -o /dev/null -w "%{http_code}" http://127.0.0.1:8082
# Kỳ vọng: 200 hoặc 302
```

### 3.2 Khởi động Caddy

```bash
# Kiểm tra Caddy
caddy version

# Start Caddy với Caddyfile
caddy run --config /etc/caddy/Caddyfile

# Kiểm tra
curl -s -o /dev/null -w "%{http_code}" \
  -u admin:password \
  https://crm-staging.dinhvanhung.com
# Kỳ vọng: 200
```

### 3.3 Kiểm tra Database

```bash
# Kiểm tra kết nối DB
psql -U espocrm -d espocrm_staging -c "SELECT version();"

# Kiểm tra số lượng bảng
psql -U espocrm -d espocrm_staging -c "\dt"
```

### 3.4 Kiểm tra MCP Minimal

```bash
# Kiểm tra API key hoạt động
curl -s -H "X-Api-Key: $(grep ESPOCRM_API_KEY /root/.hermes/espocrm-staging-api.env | cut -d= -f2)" \
  http://127.0.0.1:8082/api/v1/App
```

---

## 4. Kiểm tra sức khỏe (Health Check)

### 4.1 Endpoint kiểm tra

```bash
# Health check tổng thể
curl -s -o /dev/null -w "%{http_code}" \
  -u admin:password \
  https://crm-staging.dinhvanhung.com

# Health check DB
psql -U espocrm -d espocrm_staging -c "SELECT 1 AS health;"
```

### 4.2 Script health check tự động

```bash
#!/bin/bash
# health-check.sh
# Kiểm tra toàn bộ hệ thống staging

PHP_CHECK=$(curl -s -o /dev/null -w "%{http_code}" http://127.0.0.1:8082 2>/dev/null)
CADDY_CHECK=$(curl -s -o /dev/null -w "%{http_code}" -u admin:password \
  https://crm-staging.dinhvanhung.com 2>/dev/null)
DB_CHECK=$(psql -U espocrm -d espocrm_staging -c "SELECT 1;" 2>/dev/null)

echo "PHP Server:   $PHP_CHECK"
echo "Caddy Proxy:  $CADDY_CHECK"
echo "Database:     $([ \"$DB_CHECK\" != \"\" ] && echo 'OK' || echo 'FAIL')"
```

---

## 5. Secret Management

**Nguyên tắc: KHÔNG lưu secret trong Git.**

| Secret                   | Nơi lưu trữ                              |
|--------------------------|------------------------------------------|
| ESPOCRM_API_KEY          | `/root/.hermes/espocrm-staging-api.env`  |
| Basic Auth password      | Caddyfile (đã hash) + file riêng         |
| Database password        | File `.env` trong thư mục EspoCRM        |
| Database connection      | `config.php` của EspoCRM                 |

File `.env.example` trong repo là mẫu — KHÔNG chứa giá trị thật.

---

## 6. Danh sách cổng (Ports)

| Cổng  | Dịch vụ              | Phạm vi     |
|-------|----------------------|-------------|
| 8082  | PHP Server (EspoCRM) | 127.0.0.1   |
| 443   | Caddy HTTPS          | 0.0.0.0     |
| 5432  | PostgreSQL           | 127.0.0.1   |

---

## 7. Log và Monitoring

| Nguồn log              | Đường dẫn                                  |
|------------------------|--------------------------------------------|
| PHP Server log         | `/var/log/espocrm/php-server.log`          |
| Caddy access log       | `/var/log/caddy/access.log`                |
| Caddy error log        | `/var/log/caddy/error.log`                 |
| PostgreSQL log         | `/var/log/postgresql/postgresql-16-main.log` |

---
