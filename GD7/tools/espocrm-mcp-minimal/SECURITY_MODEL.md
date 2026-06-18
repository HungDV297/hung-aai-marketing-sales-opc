# Security Model — Mô hình bảo mật MCP EspoCRM

## 1. Agent Permission Model

Agent AI chỉ được cấp quyền **read + limited write** trên các entity được cho phép:

- **Read tự do:** Lead, Opportunity, Account (Customer), Pipeline
- **Write giới hạn:** Chỉ các field trong `FIELD_ALLOWLIST.yaml`
- **Bị cấm tuyệt đối:** Xoá, export, quản trị người dùng, thay đổi giá, truy vấn SQL, thực thi code

Mọi request write đều được kiểm tra theo `TOOL_ALLOWLIST.yaml` trước khi thực thi.

## 2. Staging Guard

Tất cả tool có hậu tố `_staging` chỉ được phép chạy trên môi trường **staging** (database riêng, không ảnh hưởng production).

- **Staging database:** `espocrm_staging` — replica cô lập của production
- **Cơ chế:** MCP server kiểm tra biến môi trường `ESPOCRM_ENV=staging` trước khi cho phép các tool `_staging`
- **Chặn production:** Nếu `ESPOCRM_ENV=production`, server trả về lỗi `403 StagingOnly: tool only allowed in staging environment`

### Danh sách tool staging:
- `crm_create_test_lead`
- `crm_update_test_lead`
- `crm_update_opportunity_stage_staging`
- `crm_update_onboarding_status_staging`
- `crm_update_customer_health_staging`

## 3. Rate Limiting

- **Giới hạn:** 100 request/phút cho mỗi agent session
- **Cơ chế:** Token bucket algorithm
- **Vượt quá:** Trả về HTTP 429 Too Many Requests
- **Reset:** Mỗi phút đồng hồ
- **Theo dõi:** Header `X-RateLimit-Remaining` trong mọi response

## 4. Input Validation

- Kiểm tra schema field trước khi ghi
- Từ chối dữ liệu không đúng định dạng (SQL injection, XSS)
- Giới hạn độ dài chuỗi (max 65,535 ký tự cho text field)

## 5. Audit Trail

Mọi hành động write đều được ghi vào audit log (xem `AUDIT_LOG_POLICY.md`).

## 6. Connection Security

- Kết nối từ MCP → EspoCRM qua API key (Bearer token)
- Tất cả request production đều qua HTTPS
- API key được lưu trong biến môi trường, không hard-code
