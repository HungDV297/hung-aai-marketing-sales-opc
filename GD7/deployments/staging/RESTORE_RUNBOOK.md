# -*- coding: utf-8 -*-

# SỔ TAY KHÔI PHỤC — RESTORE RUNBOOK
# EspoCRM Staging — Marketing & Sales OPC

> **Phiên bản:** 1.0
> **Ngày tạo:** 18/06/2026
> **Mức độ ưu tiên:** CAO — Khôi phục trong vòng 30 phút
> **Người thực hiện:** NguyenLinh (Tech Lead)
> **Người xác nhận:** LinhAn (Orchestrator)

---

## 1. Tình huống khôi phục

| Tình huống                 | Mức độ | Mô tả                                        |
|----------------------------|--------|----------------------------------------------|
| Database corrupted         | CAO    | Lỗi dữ liệu, rollback DB                     |
| MCP Minimal lỗi            | TRUNG  | Tool allowlist/denylist sai                  |
| Cấu hình Caddy sai         | THẤP   | Proxy sai, mất HTTPS                         |
| Mất toàn bộ hệ thống       | CAO    | Phải rebuild từ backup                       |

---

## 2. Khôi phục Database

### 2.1 Chuẩn bị

```bash
# Kiểm tra file backup mới nhất
BACKUP_DIR="/var/backups/espocrm-staging"
LATEST_BACKUP=$(ls -t "$BACKUP_DIR"/espocrm_staging_*.sql.gz | head -1)

echo "Backup sẽ dùng: $LATEST_BACKUP"

# Kiểm tra backup
if [ ! -f "$LATEST_BACKUP" ]; then
  echo "LỖI: Không tìm thấy file backup!"
  exit 1
fi
```

### 2.2 Tắt ứng dụng

```bash
# Dừng PHP Server (nếu đang chạy)
kill $(pgrep -f "php -S 127.0.0.1:8082") 2>/dev/null || true

# Kiểm tra không còn process PHP 8082
ss -tlnp | grep 8082 || echo "OK: Port 8082 đã giải phóng"
```

### 2.3 Backup DB hiện tại (phòng ngừa)

```bash
# Luôn backup DB hiện tại trước khi restore
CURRENT_BACKUP="${BACKUP_DIR}/espocrm_staging_PRE_RESTORE_$(date +%Y%m%d_%H%M%S).sql.gz"
pg_dump -U espocrm -d espocrm_staging --format=custom --compress=9 > "${CURRENT_BACKUP%.gz}"
gzip -f "${CURRENT_BACKUP%.gz}"
echo "Đã backup DB hiện tại: $CURRENT_BACKUP"
```

### 2.4 Restore database

```bash
# Giải nén và restore
gunzip -c "$LATEST_BACKUP" | pg_restore \
  --dbname=espocrm_staging \
  --username=espocrm \
  --clean \
  --if-exists \
  --verbose 2>&1 | tail -20

# Kiểm tra kết quả
if [ $? -eq 0 ]; then
  echo "✅ Restore database thành công!"
else
  echo "❌ Restore database THẤT BẠI! Kiểm tra log."
  exit 1
fi
```

### 2.5 Kiểm tra sau restore

```bash
# Kiểm tra số bảng
TABLE_COUNT=$(psql -U espocrm -d espocrm_staging -t -c \
  "SELECT count(*) FROM information_schema.tables WHERE table_schema='public';")
echo "Số bảng sau restore: $TABLE_COUNT"

# Kiểm tra bảng quan trọng
psql -U espocrm -d espocrm_staging -c "\dt" | head -20

# Kiểm tra dữ liệu mẫu
psql -U espocrm -d espocrm_staging -c "SELECT count(*) FROM lead;"
psql -U espocrm -d espocrm_staging -c "SELECT count(*) FROM opportunity;"
```

---

## 3. Khôi phục Cấu hình MCP Minimal

### 3.1 Restore từ Git

```bash
cd /root/NhanVien/LinhAn/PhongMarketingSales/GD5/tools/espocrm-mcp-minimal/

# Xem lịch sử commit
git log --oneline -10

# Restore về commit mong muốn
git reset --hard <commit-hash>

# Hoặc restore file cụ thể
git checkout <commit-hash> -- TOOL_ALLOWLIST.yaml
git checkout <commit-hash> -- FIELD_ALLOWLIST.yaml
```

### 3.2 Kiểm tra syntax

```bash
# Kiểm tra YAML
python3 -c "import yaml; yaml.safe_load(open('TOOL_ALLOWLIST.yaml')); print('YAML OK')"
python3 -c "import yaml; yaml.safe_load(open('TOOL_DENYLIST.yaml')); print('YAML OK')"
```

---

## 4. Khôi phục Cấu hình Caddy

### 4.1 Restore từ backup

```bash
# Tìm bản backup Caddy gần nhất
CADDY_BACKUP="/var/backups/espocrm-staging/caddy"
LATEST_CADDY=$(ls -t "$CADDY_BACKUP"/Caddyfile.* | head -1)

# Restore
cp "$LATEST_CADDY" /etc/caddy/Caddyfile

# Kiểm tra syntax
caddy validate --config /etc/caddy/Caddyfile

# Reload Caddy
caddy reload --config /etc/caddy/Caddyfile
```

### 4.2 Kiểm tra Caddy hoạt động

```bash
# Kiểm tra Caddy
curl -s -o /dev/null -w "%{http_code}" -u admin:password \
  https://crm-staging.dinhvanhung.com
# Kỳ vọng: 200
```

---

## 5. Khôi phục API Key / Env

```bash
# API key nằm ở
cat /root/.hermes/espocrm-staging-api.env

# Nếu mất, tạo lại từ bản backup
# Hoặc cập nhật từ bản lưu an toàn (password manager)
```

**Lưu ý:** API key KHÔNG có trong Git. Phải lấy từ nơi lưu trữ an toàn (password manager, backup riêng).

---

## 6. Khởi động lại toàn bộ hệ thống

```bash
#!/bin/bash
# full-restart-sequence.sh

echo "=== Bước 1: Khởi động PostgreSQL ==="
systemctl start postgresql
sleep 2

echo "=== Bước 2: Kiểm tra DB ==="
psql -U espocrm -d espocrm_staging -c "SELECT 1;" || exit 1

echo "=== Bước 3: Khởi động PHP Server ==="
cd /path/to/espocrm
nohup php -S 127.0.0.1:8082 -t . > /var/log/espocrm/php-server.log 2>&1 &
sleep 2

echo "=== Bước 4: Kiểm tra PHP ==="
curl -s -o /dev/null -w "%{http_code}" http://127.0.0.1:8082 || exit 1

echo "=== Bước 5: Khởi động Caddy ==="
systemctl start caddy
sleep 2

echo "=== Bước 6: Kiểm tra tổng thể ==="
curl -s -o /dev/null -w "%{http_code}" -u admin:password \
  https://crm-staging.dinhvanhung.com

echo ""
echo "=== HOÀN TẤT ==="
```

---

## 7. Checklist sau khôi phục

- [ ] Database restore thành công (kiểm tra số bảng, dữ liệu)
- [ ] PHP Server chạy và phản hồi
- [ ] Caddy hoạt động HTTPS
- [ ] Basic Auth hoạt động
- [ ] MCP Minimal kết nối được đến API
- [ ] Health check script chạy OK
- [ ] Backup tự động được kích hoạt lại (cron)
- [ ] Ghi incident vào audit log

---

## 8. Khi restore thất bại

1. **Không panic** — DB hiện tại đã được backup ở bước 2.3.
2. Kiểm tra log:
   ```bash
   journalctl -u postgresql --no-pager -n 100
   ```
3. Restore lại DB hiện tại:
   ```bash
   CURRENT_BACKUP=$(ls -t /var/backups/espocrm-staging/espocrm_staging_PRE_RESTORE_*.sql.gz | head -1)
   gunzip -c "$CURRENT_BACKUP" | pg_restore --dbname=espocrm_staging --username=espocrm --clean
   ```
4. Liên hệ LinhAn nếu vẫn thất bại.

---
