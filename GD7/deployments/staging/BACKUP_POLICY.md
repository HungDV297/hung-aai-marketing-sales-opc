# -*- coding: utf-8 -*-

# CHÍNH SÁCH SAO LƯU — BACKUP POLICY
# EspoCRM Staging — Marketing & Sales OPC

> **Phiên bản:** 1.0
> **Ngày tạo:** 18/06/2026
> **Chu kỳ backup:** Hàng ngày
> **Thời gian lưu:** 7 ngày
> **Chịu trách nhiệm:** NguyenLinh (Tech Lead)

---

## 1. Phạm vi backup

| Thành phần       | Phương pháp backup                  | Tần suất  | Lưu giữ |
|------------------|-------------------------------------|-----------|---------|
| PostgreSQL DB    | pg_dump (full)                      | Daily     | 7 ngày  |
| Cấu hình Caddy   | Copy file Caddyfile                 | Mỗi lần deploy | Vĩnh viễn (Git) |
| Cấu hình MCP     | Git (code + config đã commit)       | Mỗi lần thay đổi | Vĩnh viễn (Git) |
| File .env        | Copy thủ công (chứa secret)         | Mỗi lần thay đổi | File riêng |
| EspoCRM code     | Git (nếu có)                        | Mỗi lần thay đổi | Vĩnh viễn (Git) |

---

## 2. Backup Database — pg_dump

### 2.1 Script backup tự động

```bash
#!/bin/bash
# /usr/local/bin/backup-espocrm-staging.sh

set -euo pipefail

# === Cấu hình ===
BACKUP_DIR="/var/backups/espocrm-staging"
DB_NAME="espocrm_staging"
DB_USER="espocrm"
TIMESTAMP=$(date +"%Y%m%d_%H%M%S")
RETENTION_DAYS=7
BACKUP_FILE="${BACKUP_DIR}/espocrm_staging_${TIMESTAMP}.sql.gz"
LOG_FILE="/var/log/espocrm/backup.log"

# === Tạo thư mục backup ===
mkdir -p "$BACKUP_DIR"

# === Backup ===
echo "[$(date '+%Y-%m-%d %H:%M:%S')] Bắt đầu backup $DB_NAME..." >> "$LOG_FILE"

pg_dump -U "$DB_USER" -d "$DB_NAME" \
  --format=custom \
  --compress=9 \
  --file="${BACKUP_FILE%.gz}" \
  --verbose 2>> "$LOG_FILE"

# Nén thêm
gzip -f "${BACKUP_FILE%.gz}"

# === Kiểm tra kết quả ===
if [ -f "$BACKUP_FILE" ]; then
  FILE_SIZE=$(du -h "$BACKUP_FILE" | cut -f1)
  echo "[$(date '+%Y-%m-%d %H:%M:%S')] Hoàn thành: $BACKUP_FILE ($FILE_SIZE)" >> "$LOG_FILE"
else
  echo "[$(date '+%Y-%m-%d %H:%M:%S')] LỖI: Backup thất bại!" >> "$LOG_FILE"
  exit 1
fi

# === Xóa backup cũ hơn $RETENTION_DAYS ngày ===
find "$BACKUP_DIR" -name "espocrm_staging_*.sql.gz" -type f -mtime +$RETENTION_DAYS \
  -exec rm -v {} \; >> "$LOG_FILE" 2>&1

echo "[$(date '+%Y-%m-%d %H:%M:%S')] Dọn dẹp hoàn tất." >> "$LOG_FILE"
```

### 2.2 Lịch chạy (Cron)

```bash
# Chạy mỗi ngày lúc 02:00 sáng
0 2 * * * /usr/local/bin/backup-espocrm-staging.sh
```

Cài cron:
```bash
crontab -e
# Thêm dòng:
0 2 * * * /usr/local/bin/backup-espocrm-staging.sh
```

---

## 3. Backup cấu hình Caddy

```bash
#!/bin/bash
# backup-caddy-config.sh

cp /etc/caddy/Caddyfile /var/backups/espocrm-staging/caddy/Caddyfile.$(date +"%Y%m%d")
echo "Caddy config backed up at $(date)"
```

---

## 4. Backup MCP Minimal

MCP Minimal được quản lý qua Git — commit đã là backup.

```bash
cd /root/NhanVien/LinhAn/PhongMarketingSales/GD5/tools/espocrm-mcp-minimal/
git add -A
git commit -m "backup: MCP config $(date +'%Y-%m-%d %H:%M')"
```

---

## 5. Nơi lưu trữ backup

| Loại backup       | Đường dẫn                              |
|-------------------|----------------------------------------|
| Database          | `/var/backups/espocrm-staging/`        |
| Caddy             | `/var/backups/espocrm-staging/caddy/`  |
| MCP Minimal       | Git repository                         |

---

## 6. Kiểm tra backup

### 6.1 Kiểm tra thủ công

```bash
# Liệt kê các file backup
ls -lh /var/backups/espocrm-staging/

# Kiểm tra file backup gần nhất
LATEST=$(ls -t /var/backups/espocrm-staging/*.sql.gz | head -1)
echo "Backup gần nhất: $LATEST"
gunzip -c "$LATEST" | pg_restore --list 2>/dev/null | head -20
```

### 6.2 Kiểm tra log backup

```bash
tail -20 /var/log/espocrm/backup.log
```

---

## 7. Xử lý lỗi backup

### 7.1 Backup thất bại

Nếu script backup báo lỗi:

1. Kiểm tra log: `tail -50 /var/log/espocrm/backup.log`
2. Kiểm tra dung lượng ổ đĩa: `df -h`
3. Kiểm tra kết nối DB: `psql -U espocrm -d espocrm_staging -c "SELECT 1;"`
4. Kiểm tra quyền ghi thư mục backup: `ls -la /var/backups/espocrm-staging/`
5. Chạy lại script thủ công: `bash /usr/local/bin/backup-espocrm-staging.sh`

### 7.2 Dung lượng backup

- Dung lượng DB trung bình: ~50–200 MB (staging, dữ liệu giả)
- Backup nén: ~10–50 MB
- Lưu 7 ngày: ~70–350 MB

---

## 8. Khôi phục thử nghiệm

**Yêu cầu:** Ít nhất 1 lần/tháng, chạy restore thử nghiệm để đảm bảo backup hoạt động.

Xem `RESTORE_RUNBOOK.md` để biết các bước chi tiết.

---
