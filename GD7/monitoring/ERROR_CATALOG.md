# Error Catalog — Danh mục lỗi thường gặp

## Lỗi kết nối

### E001: MCP Server Không Khởi Động Được
- **Mã lỗi:** `MCP_STARTUP_FAILED`
- **Nguyên nhân:** Port đã được sử dụng, thiếu biến môi trường, lỗi cấu hình
- **Triệu chứng:** Docker container exit ngay sau khi start
- **Giải pháp:**
  1. Kiểm tra port: `netstat -tlnp | grep <port>`
  2. Kiểm tra file `.env` có đầy đủ biến không
  3. Xem logs: `docker logs espocrm-mcp`

### E002: EspoCRM API Không Kết Nối Được
- **Mã lỗi:** `ESPOCRM_CONNECTION_FAILED`
- **Nguyên nhân:** EspoCRM không chạy, sai URL, sai API key
- **Triệu chứng:** health check trả về `espocrm_connected: false`
- **Giải pháp:**
  1. Kiểm tra EspoCRM: `curl http://localhost:8082/api/v1/Ping`
  2. Kiểm tra API key trong `.env`
  3. Kiểm tra network: `docker network ls`

### E003: Database Connection Lost
- **Mã lỗi:** `DB_CONNECTION_LOST`
- **Nguyên nhân:** PostgreSQL crash, network partition, credential sai
- **Triệu chứng:** Mọi query CRM đều thất bại
- **Giải pháp:** Xem Incident Runbook mục DB Recovery

---

## Lỗi bảo mật

### E010: Staging Tool Gọi Trên Production
- **Mã lỗi:** `STAGING_ONLY_VIOLATION`
- **Nguyên nhân:** Agent gọi tool `_staging` trên môi trường production
- **Triệu chứng:** HTTP 403 "StagingOnly"
- **Giải pháp:**
  1. Kiểm tra `ESPOCRM_ENV` có đúng không
  2. Agent cần được cấu hình đúng môi trường

### E011: Denied Tool Bị Gọi
- **Mã lỗi:** `TOOL_NOT_ALLOWED`
- **Nguyên nhân:** Agent cố gọi tool trong denylist
- **Triệu chứng:** HTTP 403 "Tool not allowed"
- **Giải pháp:**
  1. Kiểm tra agent configuration
  2. Cập nhật TOOL_ALLOWLIST nếu cần

### E012: Field Không Được Phép Ghi
- **Mã lỗi:** `FIELD_NOT_IN_ALLOWLIST`
- **Nguyên nhân:** Agent cố ghi field không có trong FIELD_ALLOWLIST
- **Triệu chứng:** HTTP 400 "Field not allowed for write"
- **Giải pháp:**
  1. Kiểm tra FIELD_ALLOWLIST.yaml
  2. Nếu cần, thêm field vào allowlist sau khi phê duyệt

---

## Lỗi rate limit

### E020: Rate Limit Exceeded
- **Mã lỗi:** `RATE_LIMIT_EXCEEDED`
- **Nguyên nhân:** Vượt quá 100 request/phút
- **Triệu chứng:** HTTP 429 Too Many Requests
- **Giải pháp:**
  1. Chờ rate limit reset (1 phút)
  2. Giảm tần suất gọi API
  3. Xem xét tăng limit nếu cần thiết

---

## Lỗi dữ liệu

### E030: Validation Error
- **Mã lỗi:** `VALIDATION_ERROR`
- **Nguyên nhân:** Dữ liệu đầu vào không đúng format
- **Triệu chứng:** HTTP 400 với chi tiết lỗi validation
- **Giải pháp:**
  1. Kiểm tra field type và giá trị
  2. Đảm bảo không có SQL injection hoặc XSS

### E031: Record Not Found
- **Mã lỗi:** `RECORD_NOT_FOUND`
- **Nguyên nhân:** ID bản ghi không tồn tại
- **Triệu chứng:** HTTP 404
- **Giải pháp:** Kiểm tra ID trước khi gọi
