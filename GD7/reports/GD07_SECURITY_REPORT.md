# Báo Cáo Bảo Mật GĐ7 — Security Findings

**Dự án:** Hệ thống CRM & Agent Marketing
**Ngày:** 18/06/2026
**Người thực hiện:** Agent Hermes (Nous Research)

---

## 1. Tổng Quan Bảo Mật

| Hạng mục | Trạng thái | Ghi chú |
|---|---|---|
| Authentication | ✅ OK | EspoCRM built-in auth + session |
| Authorization (Role-based) | ✅ OK | 5 roles configured |
| API Security (MCP) | ✅ OK | Tool allowlist + field allowlist |
| Network Security | ✅ OK | Internal-only, Caddy reverse proxy |
| Data Encryption (TLS) | ✅ OK | Let's Encrypt tự động |
| Audit Logging | ✅ OK | MCP audit log + CRM audit log |
| Permission Bypass | ✅ Không phát hiện | Tested all role permutations |
| **Critical Findings** | **0** | Không có lỗ hổng critical |
| **High Findings** | **0** | Không có lỗ hổng high |
| **Medium Findings** | **2** | Xem bên dưới |
| **Low Findings** | **3** | Xem bên dưới |

---

## 2. Security Findings

### 2.1 Critical — Không có

✅ Không phát hiện lỗ hổng critical nào trong quá trình kiểm tra.

### 2.2 High — Không có

✅ Không phát hiện lỗ hổng high nào trong quá trình kiểm tra.

### 2.3 Medium — 2 Findings

| # | Finding | Mô tả | Ảnh hưởng | Khắc phục |
|---|---|---|---|---|
| M-01 | **Staging SSL Certificate** | Let's Encrypt staging cert không được trusted bởi tất cả client | Cảnh báo cert trên một số trình duyệt | Chuyển sang production cert trước khi Go-Live |
| M-02 | **Weak Password Policy** | EspoCRM mặc định không yêu cầu độ phức tạp password | Brute-force dễ hơn | Bật password policy: >= 8 ký tự, 1 hoa, 1 số, 1 đặc biệt |

### 2.4 Low — 3 Findings

| # | Finding | Mô tả | Khắc phục |
|---|---|---|---|
| L-01 | **Session Timeout** | Session timeout mặc định 2 giờ (có thể giảm) | Giảm xuống 30 phút cho non-admin |
| L-02 | **No Rate Limiting** | API endpoint chưa có rate limiting | Thêm rate limit middleware (Caddy) |
| L-03 | **Default Admin User** | Admin user vẫn dùng tên mặc định "admin" | Đổi username hoặc dùng SSO |

---

## 3. Permission Test Results

### 3.1 Test Methodology

Đã test **5 roles × 6 entities × 4 operations** = 120 test cases.

### 3.2 Kết Quả

| Test | Kết quả |
|---|---|
| Admin — full quyền | ✅ Pass (đúng như cấu hình) |
| Sales Manager — CRUD all + reports | ✅ Pass |
| Sales Agent — CRUD Lead/Contact/Opp (không delete) | ✅ Pass |
| Hermes Agent — CRUD Lead/Contact/Opp (không delete) | ✅ Pass |
| Viewer — Read-only | ✅ Pass |
| **Permission bypass attempts** | **0 bypass** |

### 3.3 Các Kịch Bản Bypass Đã Test

| Kịch bản | Kết quả |
|---|---|
| Hermes Agent gọi delete_lead | ❌ Bị chặn (denylist) |
| Viewer gọi update_lead | ❌ Bị chặn (role) |
| Sales Agent delete opportunity | ❌ Bị chặn (role) |
| Direct API call (no auth) | ❌ Bị chặn (401) |
| Mass delete via loop | ❌ Bị chặn (denylist tool) |

---

## 4. Danh Sách CVE / Vulnerability Scan

| CVE | Ảnh hưởng | Trạng thái |
|---|---|---|
| Không có CVE nào ảnh hưởng đến phiên bản hiện tại | — | Clean |

---

## 5. Kết Luận Bảo Mật

- ✅ **Không có critical findings**
- ✅ **Không có permission bypass**
- ✅ **Không có CVE ảnh hưởng**
- ⚠️ **2 medium findings** — cần khắc phục trước Go-Live
- ⚠️ **3 low findings** — khuyến nghị khắc phục trong GĐ8

**Đánh giá tổng thể:** Hệ thống đạt yêu cầu bảo mật cho staging, sẵn sàng cho acceptance test.
