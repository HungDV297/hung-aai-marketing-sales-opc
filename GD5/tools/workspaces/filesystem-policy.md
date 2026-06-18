# WORKSPACE & FILESYSTEM POLICY — Phòng Marketing-Sales OPC
# Tham chiếu: XayDungPhongMarketingSalse_OPC_GD5.md §10
# GD05-025

---

## 1. Filesystem Policy

### Mỗi Agent được cấp workspace riêng

| Agent | Workspace path | Quyền |
|-------|---------------|:-----:|
| AlexHormozi | `/workspace/alex-hormozi/` | Read/Write |
| ThaoTran | `/workspace/thao-tran/` | Read/Write |
| NguyenPhuoc | `/workspace/nguyen-phuoc/` | Read/Write |
| VyVy | `/workspace/vy-vy/` | Read/Write |
| NguyenNga | `/workspace/nguyen-nga/` | Read/Write |

### Quy tắc

- Mỗi Agent chỉ thấy workspace của mình
- Không đọc workspace của Agent khác
- Output file lưu trong workspace riêng
- Dữ liệu tạm (temp) có thể lưu tối đa 7 ngày
- Không lưu API key, password, token trong file

---

## 2. Web Search Policy

- AlexHormozi: Full — nghiên cứu thị trường
- ThaoTran: Giới hạn — chỉ search content ideas, keywords
- NguyenPhuoc: Giới hạn — chỉ search CRM, EspoCRM docs
- VyVy: Không mặc định
- NguyenNga: Không mặc định

### Quy tắc web search

- Không search thông tin cá nhân của người khác
- Không tải file không rõ nguồn gốc
- Không dùng thông tin search để đưa ra khuyến nghị tài chính
- Có audit log mọi search

---

## 3. Repository Policy

- **Read:** Tất cả Agent được đọc repo được cấp
- **Write:** Chỉ Agent có nhiệm vụ content/SOP được write

| Hành động | Cho phép? | Agent |
|-----------|:---------:|-------|
| Đọc SKILL.md | ✅ Tất cả | |
| Ghi SKILL.md | ❌ | Chỉ LinhAn |
| Đọc knowledge | ✅ Tất cả | |
| Ghi knowledge | ❌ | Chỉ LinhAn |
| Ghi content output | ✅ | ThaoTran |
| Ghi sales SOP | ✅ | VyVy |
| Ghi CS SOP | ✅ | NguyenNga |
| Ghi CRM spec | ✅ | NguyenPhuoc |

---

## 4. Quy tắc chung cho GĐ5

- Tất cả hoạt động trong môi trường **DEVELOPMENT**
- **KHÔNG** có production access
- **KHÔNG** có dữ liệu khách thật
- **KHÔNG** có external action thật (gửi email, đăng bài, chạy quảng cáo)
- Mọi write action phải có audit log
- LinhAn có quyền truy cập toàn bộ workspace để orchestrate

---

*Workspace Policy v1.0 — GĐ5 Development — LinhAn 2026-06-18*
