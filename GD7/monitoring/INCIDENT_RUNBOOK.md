# Incident Runbook — Quy trình xử lý incident

## Mục đích

Hướng dẫn từng bước xử lý các incident phổ biến cho hệ thống MCP EspoCRM.

---

## 1. MCP Server Down

**Mức độ:** CRITICAL

**Phát hiện:** Alert Rule 1 — Health check thất bại 3 lần liên tiếp

**Các bước xử lý:**

### Bước 1: Xác nhận sự cố
```bash
# Kiểm tra container
docker ps -a | grep espocrm-mcp

# Kiểm tra logs
docker logs --tail 50 espocrm-mcp

# Kiểm tra port
netstat -tlnp | grep 8085
```

### Bước 2: Khởi động lại MCP Server
```bash
docker restart espocrm-mcp
# hoặc
docker-compose restart espocrm-mcp
```

### Bước 3: Kiểm tra sau restart
```bash
curl -s http://localhost:8085/health | jq .
# Expected: { "status": "ok", "espocrm_connected": true }
```

### Bước 4: Nếu vẫn không hoạt động
```bash
# Kiểm tra toàn bộ system health
docker-compose ps
# Kiểm tra resource
docker stats espocrm-mcp --no-stream
# Xoá và tạo lại container
docker-compose down && docker-compose up -d
```

### Bước 5: Escalation
- Nếu sau 5 phút chưa khắc phục → Gọi on-call DevOps
- Ghi lại nguyên nhân vào post-mortem

---

## 2. EspoCRM API Down

**Mức độ:** CRITICAL

**Phát hiện:** Alert Rule 2 — Ping trả về != 200

**Các bước xử lý:**

### Bước 1: Kiểm tra trực tiếp
```bash
curl -v http://localhost:8082/api/v1/Ping
```

### Bước 2: Kiểm tra EspoCRM container
```bash
docker logs --tail 50 espocrm
docker inspect espocrm | grep Status
```

### Bước 3: Kiểm tra database
```bash
pg_isready -h localhost -p 5432 -U espocrm
docker logs --tail 50 espocrm-db
```

### Bước 4: Khởi động lại
```bash
docker restart espocrm
# hoặc
docker-compose restart espocrm
```

### Bước 5: Nếu DB lỗi
→ Chuyển sang Runbook mục DB Recovery bên dưới

---

## 3. Database Recovery

**Mức độ:** CRITICAL

### Bước 1: Xác định trạng thái DB
```bash
# Kiểm tra kết nối
pg_isready -h localhost -p 5432 -U espocrm

# Kiểm tra disk
df -h /var/lib/postgresql

# Kiểm tra connections
psql -U espocrm -c "SELECT count(*) FROM pg_stat_activity;"
```

### Bước 2: Restore từ backup
```bash
# Liệt kê các bản backup có sẵn
ls -la /backups/postgres/

# Restore bản backup gần nhất
pg_restore -U espocrm -d espocrm /backups/postgres/espocrm_$(date +%Y%m%d).dump
```

### Bước 3: Verify
```bash
# Kiểm tra số lượng records
psql -U espocrm -c "SELECT count(*) FROM lead;"
psql -U espocrm -c "SELECT count(*) FROM opportunity;"
```

---

## 4. Security Incident (Staging Guard Triggered)

**Mức độ:** CRITICAL

### Bước 1: Cô lập ngay lập tức
```bash
# Dừng MCP server
docker stop espocrm-mcp

# Kiểm tra audit log
tail -100 /var/log/espocrm-mcp/audit.log | grep STAGING_ONLY
```

### Bước 2: Xác định agent vi phạm
- Kiểm tra `agent_id` trong audit log
- Xác định task/campaign liên quan

### Bước 3: Revoke agent access
- Cập nhật config để chặn agent
- Reset API key nếu cần

### Bước 4: Post-mortem
- Ghi lại timeline
- Xác định root cause
- Cập nhật security model nếu cần

---

## 5. Rate Limit Bị Vượt

**Mức độ:** HIGH

### Bước 1: Xác định agent gây lỗi
```bash
tail -100 /var/log/espocrm-mcp/audit.log | grep RATE_LIMIT
```

### Bước 2: Kiểm tra traffic
```bash
# Xem request rate hiện tại
curl -s http://localhost:8085/metrics | grep rate_limit
```

### Bước 3: Giảm tải
- Giới hạn concurrent tasks
- Tăng khoảng delay giữa các request

---

## Thông tin liên hệ on-call

| Vai trò       | Tên     | Số điện thoại  | Email              |
|---------------|---------|----------------|--------------------|
| DevOps on-call | [Tên]  | [SĐT]          | [email]            |
| DB admin      | [Tên]  | [SĐT]          | [email]            |
| Security      | [Tên]  | [SĐT]          | [email]            |
