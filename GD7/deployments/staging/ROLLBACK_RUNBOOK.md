# -*- coding: utf-8 -*-

# SỔ TAY ROLLBACK — ROLLBACK RUNBOOK
# EspoCRM Staging — Marketing & Sales OPC

> **Phiên bản:** 1.0
> **Ngày tạo:** 18/06/2026
> **Mục đích:** Rollback nhanh khi deploy thất bại hoặc cấu hình sai
> **Thời gian mục tiêu (RTO):** 15 phút
> **Người thực hiện:** NguyenLinh (Tech Lead)

---

## 1. Nguyên tắc rollback

1. **An toàn trước tiên:** Luôn backup trạng thái hiện tại trước khi rollback.
2. **Rollback có thứ tự:** Caddy → DB → MCP (từ ngoài vào trong).
3. **Kiểm tra sau mỗi bước:** Không chuyển bước nếu bước trước thất bại.
4. **Ghi log:** Mọi rollback phải ghi vào audit log.

---

## 2. Rollback Caddy Reverse Proxy

### 2.1 Tình huống

- Cấu hình Caddyfile sai (syntax error, sai upstream, mất HTTPS).
- Basic Auth không hoạt động đúng.
- Rate limit quá chặt.

### 2.2 Rollback Caddyfile

```bash
# Bước 1: Xác định phiên bản Caddyfile trước đó
# Backup được lưu tại:
ls -lt /var/backups/espocrm-staging/caddy/

# Bước 2: Restore phiên bản ổn định trước
cp /var/backups/espocrm-staging/caddy/Caddyfile.20260617 /etc/caddy/Caddyfile

# Bước 3: Validate syntax
caddy validate --config /etc/caddy/Caddyfile
if [ $? -ne 0 ]; then
  echo "LỖI: Caddyfile syntax sai, thử phiên bản khác!"
  exit 1
fi

# Bước 4: Reload Caddy (không downtime)
caddy reload --config /etc/caddy/Caddyfile

# Bước 5: Kiểm tra
curl -s -o /dev/null -w "%{http_code}" -u admin:password \
  https://crm-staging.dinhvanhung.com
# Kỳ vọng: 200
```

### 2.3 Fallback — Dùng Caddy binary backup

```bash
# Nếu Caddy mới bị lỗi, rollback binary
# Backup binary thường ở /usr/local/bin/caddy.bak
cp /usr/local/bin/caddy.bak /usr/local/bin/caddy
systemctl restart caddy
```

---

## 3. Rollback Database

### 3.1 Tình huống

- Dữ liệu bị corrupted do migration sai.
- Mất dữ liệu do lỗi application.
- Rollback sau deploy thất bại.

### 3.2 Rollback DB

```bash
# Bước 1: Kiểm tra backup mới nhất
BACKUP_DIR="/var/backups/espocrm-staging"
echo "=== Các backup có sẵn ==="
ls -lh "$BACKUP_DIR"/*.sql.gz

# Chọn backup mong muốn (mặc định là backup mới nhất trước deploy)
# Nếu deploy lúc 10:00, chọn backup lúc 02:00 cùng ngày
ROLLBACK_BACKUP=$(ls -t "$BACKUP_DIR"/espocrm_staging_*.sql.gz | head -1)
echo "Backup rollback: $ROLLBACK_BACKUP"

# Bước 2: Backup DB hiện tại (phòng ngừa)
CURRENT_BACKUP="${BACKUP_DIR}/espocrm_staging_ROLLBACK_SAVE_$(date +%Y%m%d_%H%M%S).sql.gz"
echo "Lưu DB hiện tại: $CURRENT_BACKUP"
pg_dump -U espocrm -d espocrm_staging --format=custom --compress=9 > "${CURRENT_BACKUP%.gz}"
gzip -f "${CURRENT_BACKUP%.gz}"

# Bước 3: Tắt PHP Server (tránh ghi dữ liệu mới)
kill $(pgrep -f "php -S 127.0.0.1:8082") 2>/dev/null || true
sleep 2

# Bước 4: Restore DB từ backup
echo "=== Bắt đầu restore DB ==="
gunzip -c "$ROLLBACK_BACKUP" | pg_restore \
  --dbname=espocrm_staging \
  --username=espocrm \
  --clean \
  --if-exists \
  --verbose 2>&1 | tail -10

if [ $? -ne 0 ]; then
  echo "❌ Rollback DB thất bại!"
  echo "Khôi phục DB từ backup dự phòng..."
  gunzip -c "$CURRENT_BACKUP" | pg_restore --dbname=espocrm_staging --username=espocrm --clean
  exit 1
fi

# Bước 5: Kiểm tra dữ liệu
echo "=== Kiểm tra sau rollback ==="
psql -U espocrm -d espocrm_staging -c "\dt" | head -10
psql -U espocrm -d espocrm_staging -c "SELECT count(*) FROM lead;"
psql -U espocrm -d espocrm_staging -c "SELECT count(*) FROM opportunity;"

# Bước 6: Khởi động lại PHP Server
cd /path/to/espocrm
nohup php -S 127.0.0.1:8082 -t . > /var/log/espocrm/php-server.log 2>&1 &
sleep 2
curl -s -o /dev/null -w "%{http_code}" http://127.0.0.1:8082

echo "✅ Rollback DB hoàn tất!"
```

---

## 4. Rollback MCP Minimal Config

### 4.1 Tình huống

- Tool allowlist/denylist sai gây lỗi agent.
- Field allowlist sai gây mất field.
- Security model sai gây chặn nhầm.

### 4.2 Rollback từ Git

```bash
# Bước 1: Vào thư mục MCP Minimal
cd /root/NhanVien/LinhAn/PhongMarketingSales/GD5/tools/espocrm-mcp-minimal/

# Bước 2: Xem commit gần đây
git log --oneline -10

# Bước 3: Rollback file cụ thể về commit ổn định
# Ví dụ: rollback TOOL_ALLOWLIST.yaml về commit abc123
git checkout abc123 -- TOOL_ALLOWLIST.yaml
git checkout abc123 -- TOOL_DENYLIST.yaml
git checkout abc123 -- FIELD_ALLOWLIST.yaml
git checkout abc123 -- SECURITY_MODEL.md

# Bước 4: Kiểm tra syntax
python3 -c "import yaml; yaml.safe_load(open('TOOL_ALLOWLIST.yaml')); print('TOOL_ALLOWLIST: OK')"
python3 -c "import yaml; yaml.safe_load(open('TOOL_DENYLIST.yaml')); print('TOOL_DENYLIST: OK')"
python3 -c "import yaml; yaml.safe_load(open('FIELD_ALLOWLIST.yaml')); print('FIELD_ALLOWLIST: OK')"

# Bước 5: Test MCP
# (Tham khảo MCP_TEST_PLAN.md để chạy test)
echo "Cần chạy MCP test để xác nhận."
```

### 4.3 Rollback toàn bộ MCP Minimal

```bash
# Nếu cần rollback toàn bộ thư mục
cd /root/NhanVien/LinhAn/PhongMarketingSales/GD5/tools/espocrm-mcp-minimal/

# Reset về commit cụ thể
git reset --hard <stable-commit-hash>

# Hoặc reset về commit cuối cùng trên branch
git reset --hard HEAD~1
```

---

## 5. Rollback toàn bộ hệ thống (Full Rollback)

Khi deploy mới gây lỗi toàn bộ — rollback mọi thứ cùng lúc.

```bash
#!/bin/bash
# full-rollback.sh

set -euo pipefail

echo "=== FULL ROLLBACK ==="
BACKUP_DIR="/var/backups/espocrm-staging"
TIMESTAMP=$(date +"%Y%m%d_%H%M%S")

# Bước 1: Dừng tất cả
echo "[1/5] Dừng dịch vụ..."
kill $(pgrep -f "php -S 127.0.0.1:8082") 2>/dev/null || true

# Bước 2: Rollback DB
echo "[2/5] Rollback database..."
ROLLBACK_DB=$(ls -t "$BACKUP_DIR"/espocrm_staging_*.sql.gz | head -1)
gunzip -c "$ROLLBACK_DB" | pg_restore --dbname=espocrm_staging --username=espocrm --clean --if-exists
echo "  → DB đã rollback về: $ROLLBACK_DB"

# Bước 3: Rollback Caddy
echo "[3/5] Rollback Caddy..."
ROLLBACK_CADDY=$(ls -t /var/backups/espocrm-staging/caddy/Caddyfile.* | head -1)
cp "$ROLLBACK_CADDY" /etc/caddy/Caddyfile
caddy validate --config /etc/caddy/Caddyfile
caddy reload --config /etc/caddy/Caddyfile
echo "  → Caddy đã rollback về: $ROLLBACK_CADDY"

# Bước 4: Rollback MCP Minimal (nếu cần)
echo "[4/5] Rollback MCP Minimal..."
cd /root/NhanVien/LinhAn/PhongMarketingSales/GD5/tools/espocrm-mcp-minimal/
git reset --hard HEAD~1 2>/dev/null || echo "  → Không có commit trước, bỏ qua."

# Bước 5: Khởi động lại
echo "[5/5] Khởi động lại..."
cd /path/to/espocrm
nohup php -S 127.0.0.1:8082 -t . > /var/log/espocrm/php-server.log 2>&1 &
sleep 3

# Kiểm tra
php_check=$(curl -s -o /dev/null -w "%{http_code}" http://127.0.0.1:8082)
caddy_check=$(curl -s -o /dev/null -w "%{http_code}" -u admin:password \
  https://crm-staging.dinhvanhung.com)

echo ""
echo "=== KẾT QUẢ ==="
echo "PHP Server:  $php_check (kỳ vọng 200/302)"
echo "Caddy Proxy: $caddy_check (kỳ vọng 200)"
echo "=== HOÀN TẤT FULL ROLLBACK ==="
```

---

## 6. Kiểm tra sau rollback

### 6.1 Checklist

- [ ] PHP Server phản hồi HTTP 200/302
- [ ] Caddy HTTPS hoạt động
- [ ] Basic Auth hoạt động
- [ ] Database kết nối được
- [ ] Dữ liệu lead/opportunity hiển thị đúng
- [ ] MCP Minimal kết nối API thành công
- [ ] Health check script pass
- [ ] Backup cron vẫn hoạt động

### 6.2 Health check commands

```bash
# PHP Server
curl -s -o /dev/null -w "PHP: %{http_code}\n" http://127.0.0.1:8082

# Caddy (qua HTTPS)
curl -s -o /dev/null -w "Caddy: %{http_code}\n" \
  -u admin:password https://crm-staging.dinhvanhung.com

# Database
psql -U espocrm -d espocrm_staging -c "SELECT 'DB OK' AS status;"
```

---

## 7. Audit Log — Rollback Incident

Sau mỗi lần rollback, PHẢI ghi:

```yaml
incident_id: "INCIDENT-2026-NNN"
timestamp: "2026-06-18 HH:MM:SS"
type: "rollback"
trigger: "Lý do rollback"
rolled_back_components:
  - database
  - caddy
  - mcp_minimal
backup_used:
  database: "espocrm_staging_20260618_020000.sql.gz"
  caddy: "Caddyfile.20260617"
result: "success"  # hoặc "failed"
restored_by: "NguyenLinh"
approved_by: "LinhAn"
notes: "Chi tiết thêm nếu cần"
```

---
