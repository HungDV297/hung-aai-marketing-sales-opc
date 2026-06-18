# TOOL PERMISSION MATRIX — Phòng Marketing-Sales OPC
# Tham chiếu: XayDungPhongMarketingSalse_OPC_GD5.md §12
# GD05-020
# Date: 2026-06-18

## Ma trận quyền Tool × Agent

| Tool ID | Tool | AlexHormozi | ThaoTran | NguyenPhuoc | VyVy | NguyenNga |
|---------|------|:-----------:|:--------:|:-----------:|:----:|:---------:|
| T-KNOW-01 | Knowledge Search | ✅ Read | ✅ Read | ✅ Read | ✅ Read | ✅ Read |
| T-WEB-01 | Web Search | ✅ Có | ✅ Có giới hạn | ✅ Có giới hạn | ❌ Mặc định | ❌ Mặc định |
| T-REPO-01 | Repository Read | ✅ Read | ✅ Read | ✅ Read | ✅ Read | ✅ Read |
| T-REPO-02 | Repository Write | ❌ | ✅ Write content | ✅ Write CRM specs | ✅ Write sales docs | ✅ Write CS docs |
| T-CRM-01 | CRM Aggregate Read | ✅ Read | ❌ | ✅ Read | ❌ | ❌ |
| T-CRM-02 | CRM Assigned Lead | ❌ | ❌ | ✅ Read/Write staging | ✅ Read/Write staging | ❌ |
| T-CRM-03 | CRM Assigned Customer | ❌ | ❌ | ✅ Read | ❌ | ✅ Read/Write staging |
| T-EMAIL-01 | Email Draft | ❌ | ✅ Draft | ❌ | ✅ Draft | ✅ Draft |
| T-CMS-01 | CMS Draft | ❌ | ✅ Draft | ❌ | ❌ | ❌ |
| T-N8N-01 | n8n Spec/Read | ❌ | ❌ | ✅ Spec/Read | ❌ | ❌ |

## Phân quyền chi tiết từng tool

### T-WEB-01: Web Search
- **AlexHormozi**: Full web search — nghiên cứu thị trường, competitor
- **ThaoTran**: Giới hạn (trend, content ideas, keywords) — không search data cá nhân
- **NguyenPhuoc**: Giới hạn (CRM best practices, EspoCRM docs)
- **VyVy**: Không mặc định — chỉ cấp khi có yêu cầu cụ thể
- **NguyenNga**: Không mặc định

### T-CRM-01 → T-CRM-03: CRM Tools
- Chỉ hoạt động sau khi **espocrm-mcp-minimal** build xong
- Chỉ kết nối **EspoCRM staging** — không production
- Dữ liệu giả — không khách hàng thật
- Mọi write action đều có audit log

## Cấm tuyệt đối — không Agent nào được phép

| Hành động | Lý do |
|-----------|-------|
| Xóa entity | Đã cấm trong MCP spec |
| Bulk export | Rủi ro data leak |
| Bulk delete | Không thể rollback |
| Admin/user management | Chỉ Hùng/LinhAn |
| Raw SQL query | Rủi ro SQL injection |
| Thay đổi giá | Chỉ qua approved pricing |
| Gửi email thật | Chưa production |
| Đăng nội dung thật | Chưa production |
| Chạy quảng cáo | Không cấp |
| Hoàn tiền | Chỉ Hùng/LinhAn |

## Ghi chú

- Tất cả quyền ở trạng thái **DEVELOPMENT** — staging only
- Khi chuyển GĐ8 (Staging), quyền sẽ được mở rộng có kiểm soát
- Khi chuyển GĐ9 (Production), cần review lại toàn bộ matrix

---

*TOOL_PERMISSION_MATRIX v1.0 — LinhAn 2026-06-18*
