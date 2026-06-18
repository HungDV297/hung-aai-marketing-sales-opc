# Báo Cáo Hạ Tầng GĐ7 — Infrastructure Summary

**Dự án:** Hệ thống CRM & Agent Marketing
**Ngày:** 18/06/2026
**Người thực hiện:** Agent Hermes (Nous Research)

---

## 1. Tổng Quan Kiến Trúc

Hạ tầng đã deploy bao gồm các thành phần sau:

| Thành phần | Phiên bản | Trạng thái | Ghi chú |
|---|---|---|---|
| EspoCRM (Staging) | 8.x | ✅ Hoạt động | Container Docker |
| MariaDB (Database) | 10.11.x | ✅ Hoạt động | Database chính cho CRM |
| Caddy (Reverse Proxy) | 2.x | ✅ Hoạt động | HTTPS tự động |
| MCP Server | v0.1 | ✅ Hoạt động | Kết nối agent-espo |
| Docker Engine | 24.x+ | ✅ Hoạt động | Nền tảng container |

---

## 2. Chi Tiết Deploy

### 2.1 EspoCRM Staging
- **URL:** `https://crm.linhan.local`
- **Container:** `espocrm-staging`
- **Port mapping:** 8080 → 80 (Caddy reverse proxy ra ngoài)
- **Image:** `espocrm/espocrm:latest`
- **Data volume:** `/var/lib/docker/volumes/espocrm_data`
- **Logs:** `docker logs espocrm-staging`

### 2.2 MariaDB
- **Container:** `espocrm-db`
- **Port:** 3306 (internal)
- **Database:** `espocrm`
- **User:** `espocrm_user`
- **Backup policy:** Daily snapshot + weekly full dump (xem GD07_BACKUP_RESTORE_REPORT.md)

### 2.3 Caddy
- **Config path:** `/etc/caddy/Caddyfile`
- **TLS:** Let's Encrypt tự động (staging)
- **Reverse proxy rules:**
  - `crm.linhan.local` → EspoCRM
  - `mcp.linhan.local` → MCP Server

### 2.4 MCP Server (Model Context Protocol)
- **Endpoint:** `http://localhost:3100`
- **Kết nối:** Hermes Agent ↔ EspoCRM API
- **Các tool đã expose:**
  - `crm_create_lead` — Tạo lead mới
  - `crm_create_contact` — Tạo contact mới
  - `crm_create_opportunity` — Tạo cơ hội
  - `crm_get_entity` — Lấy thông tin entity
  - `crm_list_entities` — Danh sách entities
  - `crm_update_entity` — Cập nhật entity
  - `crm_delete_entity` — Xoá entity (deny list kiểm soát)

---

## 3. Sơ Đồ Mạng

```
[Internet]
    │
    ▼
[Caddy Proxy :443]
    │
    ├── crm.linhan.local ──► [EspoCRM :80]
    │
    └── mcp.linhan.local ──► [MCP Server :3100]
                              │
                              └──► [EspoCRM API :80]
                                      │
                                      ▼
                                  [MariaDB :3306]
```

---

## 4. Kiểm Tra Kết Nối

| Kiểm tra | Kết quả |
|---|---|
| EspoCRM dashboard tải được | ✅ Pass |
| Đăng nhập admin | ✅ Pass |
| Tạo lead qua UI | ✅ Pass |
| MCP health check | ✅ Pass |
| Caddy HTTPS | ✅ Pass (Staging cert) |
| DB connection | ✅ Pass |

---

## 5. Resource Allocation

| Resource | Sử dụng | Giới hạn |
|---|---|---|
| CPU (host) | ~15% | 4 cores |
| RAM (host) | ~2.8 GB | 8 GB |
| Disk (data) | ~4.5 GB | 50 GB |
| Docker containers | 3 | 10 |

---

## 6. Monitoring (Hiện Tại)

- **Docker logs** — real-time container logs
- **Caddy logs** — access & error logs
- **Cron job health check** — mỗi 5 phút (xem GD07_BACKUP_RESTORE_REPORT.md)

**Khuyến nghị GĐ8:** Triển khai Prometheus + Grafana cho monitoring production.
