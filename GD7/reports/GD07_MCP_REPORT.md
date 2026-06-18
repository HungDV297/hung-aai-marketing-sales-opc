# Báo Cáo MCP GĐ7 — Allowlist, Denylist, Field Allowlist, Audit Log

**Dự án:** Hệ thống CRM & Agent Marketing
**Ngày:** 18/06/2026
**Người thực hiện:** Agent Hermes (Nous Research)

---

## 1. MCP Server Overview

- **Server:** MCP (Model Context Protocol) Server
- **Kết nối tới:** EspoCRM API
- **Endpoint nội bộ:** `http://localhost:3100`
- **Giao thức:** JSON-RPC over HTTP

---

## 2. Tool Allowlist

Các tool được phép gọi qua MCP:

| Tool | Entity | Mô tả | Cho phép |
|---|---|---|---|
| `crm_create_lead` | Lead | Tạo khách hàng tiềm năng | ✅ |
| `crm_create_contact` | Contact | Tạo khách hàng | ✅ |
| `crm_create_opportunity` | Opportunity | Tạo cơ hội kinh doanh | ✅ |
| `crm_get_entity` | All | Lấy thông tin entity | ✅ |
| `crm_list_entities` | All | Danh sách entity | ✅ |
| `crm_update_entity` | Lead, Contact, Opp | Cập nhật entity | ✅ |
| `crm_delete_entity` | — | Xoá entity | ❌ (Blocked) |

### 2.1 Entity Allowlist theo Tool

| Tool | Lead | Contact | Opportunity | Account |
|---|---|---|---|---|
| `crm_get_entity` | ✅ | ✅ | ✅ | ✅ |
| `crm_list_entities` | ✅ | ✅ | ✅ | ✅ |
| `crm_create_*` | ✅ | ✅ | ✅ | ❌ |
| `crm_update_entity` | ✅ | ✅ | ✅ | ❌ |
| `crm_delete_entity` | ❌ | ❌ | ❌ | ❌ |

---

## 3. Denylist

### 3.1 Operations bị cấm

| Hành động | Lý do cấm |
|---|---|
| `crm_delete_entity` | Bảo vệ dữ liệu — không cho phép xoá qua MCP |
| Update `assignedUserId` của entity đã close | Chống thay đổi lịch sử |
| Delete Account | Chỉ Admin thực hiện qua UI |
| Mass update > 100 records | Giới hạn để tránh abuse |

### 3.2 IP Denylist

| Dải IP | Lý do |
|---|---|
| 10.0.0.0/8 | Internal-only (cho phép local) |
| 0.0.0.0/0 | Chỉ cho phép từ localhost và trusted subnet |

---

## 4. Field Allowlist (Các Field Cho Phép Ghi Qua MCP)

### 4.1 Lead — Fields cho phép ghi

| Field | Ghi chú |
|---|---|
| `name` | ✅ |
| `emailAddress` | ✅ |
| `phoneNumber` | ✅ |
| `status` | ✅ (chỉ New, Contacted, Qualified) |
| `source` | ✅ |
| `description` | ✅ |
| `assignedUserId` | ✅ |
| `teamsIds` | ✅ |

**Field cấm ghi:** `createdAt`, `modifiedAt`, `createdById`, `deleted`

### 4.2 Contact — Fields cho phép ghi

| Field | Ghi chú |
|---|---|
| `firstName` | ✅ |
| `lastName` | ✅ |
| `emailAddress` | ✅ |
| `phoneNumber` | ✅ |
| `description` | ✅ |

**Field cấm ghi:** `createdAt`, `modifiedAt`, `deleted`

### 4.3 Opportunity — Fields cho phép ghi

| Field | Ghi chú |
|---|---|
| `name` | ✅ |
| `amount` | ✅ |
| `stage` | ✅ |
| `probability` | ✅ |
| `closeDate` | ✅ |

**Field cấm ghi:** `createdAt`, `modifiedAt`, `deleted`, `stage` (nếu đã là Closed Won/Lost)

---

## 5. Audit Log

### 5.1 Cấu Trúc Audit Log

| Trường | Mô tả |
|---|---|
| `timestamp` | Thời gian thực hiện |
| `agent` | Hermes Agent ID |
| `tool` | Tên tool được gọi |
| `entity` | Entity type |
| `entityId` | ID của entity |
| `action` | create / read / update / delete |
| `changes` | Diff các field thay đổi |
| `status` | success / denied / error |
| `reason` | Lý do nếu bị deny |

### 5.2 Audit Log Mẫu

```
[2026-06-18 08:30:15] tool=crm_create_lead | entity=Lead | action=create | status=success
[2026-06-18 08:31:42] tool=crm_get_entity | entity=Lead/5 | action=read | status=success
[2026-06-18 08:32:10] tool=crm_delete_entity | entity=Lead/5 | action=delete | status=denied | reason=Tool not in allowlist
[2026-06-18 08:35:00] tool=crm_update_entity | entity=Lead/5 | action=update | changes: status: Contacted→Qualified | status=success
```

### 5.3 Lưu Trữ Audit

- **Vị trí:** `/var/log/hermes/mcp-audit.log`
- **Rotation:** Daily, giữ 30 ngày
- **Format:** JSON lines
- **Retention policy:** 90 ngày (online), 1 năm (archive)

### 5.4 Kết Quả Kiểm Tra Audit

| Test | Kết quả |
|---|---|
| Audit log ghi nhận khi tạo entity | ✅ Pass |
| Audit log ghi nhận khi đọc entity | ✅ Pass |
| Audit log ghi nhận khi cập nhật entity | ✅ Pass |
| Audit log ghi nhận khi từ chối delete | ✅ Pass |
| Audit log không ghi các request hợp lệ | ✅ Pass |
| Log rotation hoạt động | ✅ Pass |

---

## 6. Kết Luận

- **Allowlist** đã được cấu hình chính xác — chỉ 6 tool được phép
- **Denylist** chặn `delete` + các field nhạy cảm
- **Field allowlist** kiểm soát field-level write access
- **Audit log** ghi nhận mọi hành động, bao gồm cả request bị từ chối
- **Không có permission bypass** phát hiện trong quá trình test
