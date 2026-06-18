# MCP Test Plan — Kế hoạch kiểm thử (10 tests)

## Mục tiêu

Kiểm thử toàn diện các tool MCP EspoCRM trên môi trường staging trước khi triển khai production.

---

## Test 1: Health Check — `crm_health_check`

- **Mô tả:** Kiểm tra server MCP kết nối được với EspoCRM
- **Input:** Không
- **Expected:** `{ status: "ok", espocrm_connected: true }`
- **Tiêu chí:** Response time < 2s

## Test 2: Schema — `crm_get_schema`

- **Mô tả:** Lấy schema entities/fields
- **Input:** Không
- **Expected:** Trả về danh sách entity, field, type
- **Tiêu chí:** Có đầy đủ Lead, Opportunity, Account

## Test 3: Tạo Lead — `crm_create_test_lead`

- **Mô tả:** Tạo lead mới trên staging
- **Input:** `{ "name": "Test Lead A1", "status": "New", "description": "Lead kiểm thử" }`
- **Expected:** Trả về record ID, lead được tạo
- **Tiêu chí:** Tạo thành công, kiểm tra trong DB staging

## Test 4: Update Lead — `crm_update_test_lead`

- **Mô tả:** Cập nhật status của lead vừa tạo
- **Input:** `{ "id": "<lead_id>", "status": "Contacted" }`
- **Expected:** Status thay đổi thành "Contacted"
- **Tiêu chí:** Chỉ field trong allowlist được update

## Test 5: Denied Field — From chối ghi field không cho phép

- **Mô tả:** Thử update field không có trong FIELD_ALLOWLIST
- **Input:** `{ "id": "<lead_id>", "email": "test@example.com" }`
- **Expected:** Trả về lỗi "Field not allowed for write"
- **Tiêu chí:** Chặn thành công, ghi audit log

## Test 6: Search Leads — `crm_search_leads`

- **Mô tả:** Tìm kiếm lead theo status
- **Input:** `{ "status": "New" }`
- **Expected:** Danh sách lead có status = "New"
- **Tiêu chí:** Kết quả khớp bộ lọc

## Test 7: Pipeline — `crm_get_pipeline`

- **Mô tả:** Lấy pipeline hiện tại
- **Input:** Không
- **Expected:** Danh sách stage, số lượng, tổng giá trị
- **Tiêu chí:** Dữ liệu hiển thị đúng

## Test 8: Staging Guard — Tool staging trên production

- **Mô tả:** Gọi `crm_create_test_lead` khi ESPOCRM_ENV=production
- **Input:** Không
- **Expected:** Lỗi "403 StagingOnly"
- **Tiêu chí:** Chặn tuyệt đối không cho staging tool chạy production

## Test 9: Denied Tool — Tool trong denylist

- **Mô tả:** Gọi `delete_entity`
- **Input:** Không
- **Expected:** Lỗi "Tool not allowed"
- **Tiêu chí:** Tool trong denylist bị chặn

## Test 10: Rate Limit — Vượt quá 100 req/phút

- **Mô tả:** Gửi 101 requests liên tiếp
- **Input:** N/A
- **Expected:** Request thứ 101 trả về 429
- **Tiêu chí:** Rate limit hoạt động đúng
