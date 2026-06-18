# Báo Cáo CRM GĐ7 — Cấu Hình Hệ Thống

**Dự án:** Hệ thống CRM & Agent Marketing
**Ngày:** 18/06/2026
**Người thực hiện:** Agent Hermes (Nous Research)

---

## 1. Entities Đã Tạo

### 1.1 Entity: Lead (Khách Hàng Tiềm Năng)

| Field | Type | Required | Ghi chú |
|---|---|---|---|
| `name` | varchar(255) | ✅ | Họ tên |
| `emailAddress` | email | ❌ | Email liên hệ |
| `phoneNumber` | phone | ❌ | Số điện thoại |
| `status` | enum | ✅ | New, Contacted, Qualified, Lost |
| `source` | enum | ❌ | Website, Referral, Hermes Agent, Event, Other |
| `campaignId` | link | ❌ | Liên kết chiến dịch |
| `assignedUserId` | link | ✅ | Nhân viên phụ trách |
| `teamsIds` | linkMultiple | ❌ | Nhóm liên quan |
| `description` | text | ❌ | Mô tả thêm |
| `hermesScore` | int | ❌ | Điểm đánh giá từ Hermes Agent |

### 1.2 Entity: Contact (Khách Hàng)

| Field | Type | Required | Ghi chú |
|---|---|---|---|
| `firstName` | varchar(100) | ✅ | Tên |
| `lastName` | varchar(100) | ✅ | Họ |
| `emailAddress` | email | ❌ | Email |
| `phoneNumber` | phone | ❌ | Điện thoại |
| `accountId` | link | ❌ | Công ty (nếu có) |
| `leadSource` | enum | ❌ | Nguồn gốc |
| `assignedUserId` | link | ✅ | Nhân viên phụ trách |
| `teamsIds` | linkMultiple | ❌ | Nhóm |
| `hermesLastContacted` | datetime | ❌ | Lần cuối Agent liên hệ |

### 1.3 Entity: Opportunity (Cơ Hội Kinh Doanh)

| Field | Type | Required | Ghi chú |
|---|---|---|---|
| `name` | varchar(255) | ✅ | Tên cơ hội |
| `amount` | currency | ❌ | Giá trị cơ hội |
| `stage` | enum | ✅ | Prospecting, Qualification, Proposal, Negotiation, Closed Won, Closed Lost |
| `probability` | int(%) | ❌ | Xác suất thành công |
| `leadSource` | enum | ❌ | Nguồn |
| `closeDate` | date | ✅ | Ngày dự kiến đóng |
| `assignedUserId` | link | ✅ | Nhân viên phụ trách |
| `teamsIds` | linkMultiple | ❌ | Nhóm |

### 1.4 Entity: Account (Công Ty)

| Field | Type | Required | Ghi chú |
|---|---|---|---|
| `name` | varchar(255) | ✅ | Tên công ty |
| `emailAddress` | email | ❌ | Email công ty |
| `phoneNumber` | phone | ❌ | Điện thoại |
| `website` | url | ❌ | Website |
| `industry` | enum | ❌ | Ngành nghề |
| `billingAddressStreet` | text | ❌ | Địa chỉ |
| `assignedUserId` | link | ✅ | Nhân viên phụ trách |

---

## 2. Pipelines (Luồng Xử Lý)

### 2.1 Sales Pipeline (Lead → Opportunity)

```
Lead (New) ──► Lead (Contacted) ──► Lead (Qualified)
                                          │
                                          ▼
                              Opportunity (Prospecting)
                                          │
                                          ▼
                              Opportunity (Qualification)
                                          │
                                          ▼
                              Opportunity (Proposal)
                                          │
                                          ▼
                              Opportunity (Negotiation)
                                          │
                              ┌───────────┴───────────┐
                              ▼                       ▼
                    Closed Won                Closed Lost
```

### 2.2 Marketing Pipeline (Campaign → Lead)

```
Campaign ──► Lead Generated ──► Lead Contacted ──► Opportunity
```

---

## 3. Roles & Permissions

| Role | Lead | Contact | Opportunity | Account | Reports |
|---|---|---|---|---|---|
| **Admin** | CRUD | CRUD | CRUD | CRUD | CRUD |
| **Sales Manager** | CRUD | CRUD | CRUD | CRUD | Read |
| **Sales Agent** | Create, Read, Update | Create, Read, Update | Create, Read, Update | Read | Không |
| **Hermes Agent** | Create, Read, Update | Create, Read, Update | Create, Read, Update | Read | Không |
| **Viewer** | Read | Read | Read | Read | Read |

### 3.1 Permission Matrix — Chi Tiết

| Hành động | Admin | Sales Mgr | Sales Agent | Hermes Agent | Viewer |
|---|---|---|---|---|---|
| Tạo Lead | ✅ | ✅ | ✅ | ✅ | ❌ |
| Xem Lead | ✅ | ✅ | ✅ | ✅ | ✅ |
| Sửa Lead | ✅ | ✅ | ✅ | ✅ | ❌ |
| Xoá Lead | ✅ | ✅ | ❌ | ❌ | ❌ |
| Chuyển Lead → Opp | ✅ | ✅ | ✅ | ✅ | ❌ |
| Xem Pipeline | ✅ | ✅ | ✅ | ✅ | ✅ |
| Xem Báo Cáo | ✅ | ✅ | ❌ | ❌ | ❌ |

---

## 4. Cấu Hình Khác

- **Email Notifications:** Bật — thông báo khi lead mới được gán
- **Follow-up Reminders:** Tự động sau 3 ngày không có activity
- **Currency:** VND (mặc định), USD (secondary)
- **Time Zone:** Asia/Ho_Chi_Minh (UTC+7)
- **Language:** Tiếng Việt (UI), English (fallback)

---

## 5. Kết Quả Kiểm Tra

| Test case | Kết quả |
|---|---|
| Tạo Lead mới qua UI | ✅ Pass |
| Tạo Lead qua MCP API | ✅ Pass |
| Chuyển Lead → Contact | ✅ Pass |
| Chuyển Lead → Opportunity | ✅ Pass |
| Phân quyền Sales Agent (không xoá) | ✅ Pass |
| Phân quyền Hermes Agent (không xoá) | ✅ Pass |
| Phân quyền Viewer (chỉ đọc) | ✅ Pass |
