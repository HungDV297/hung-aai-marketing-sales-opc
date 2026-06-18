# Báo Cáo Workflow Hermes GĐ7 — 10 Workflows + Kanban + Handoff

**Dự án:** Hệ thống CRM & Agent Marketing
**Ngày:** 18/06/2026
**Người thực hiện:** Agent Hermes (Nous Research)

---

## 1. Danh Sách 10 Workflows Hermes

### WF-01: Tiếp nhận Lead từ Website
```
Website Form → Webhook → Hermes Agent → Tạo Lead (CRM) → Gán Sales Agent
```
- **Trigger:** Webhook từ form website
- **Hermes action:** Parse data → tạo Lead → assign user
- **Trạng thái:** ✅ Triển khai

### WF-02: Phân phối Lead tự động
```
Lead Mới → Hermes kiểm tra source → Phân loại (Hot/Warm/Cold) → Gán đúng team
```
- **Trigger:** Lead.created
- **Hermes action:** Scoring → routing → assign
- **Trạng thái:** ✅ Triển khai

### WF-03: Tự động gửi email chào mừng
```
Lead Mới (Contacted) → Hermes trigger → Gửi email chào mừng → Log activity
```
- **Trigger:** Lead status = Contacted
- **Hermes action:** Gọi email integration → log vào CRM
- **Trạng thái:** ✅ Triển khai

### WF-04: Nhắc nhở follow-up
```
Lead không có activity > 3 ngày → Hermes check → Notify assigned user
```
- **Trigger:** Cron job hàng ngày
- **Hermes action:** Query CRM → tìm lead stale → gửi notification
- **Trạng thái:** ✅ Triển khai

### WF-05: Chuyển Lead → Opportunity
```
Lead (Qualified) → Hermes tạo Opportunity → Cập nhật pipeline
```
- **Trigger:** Lead status = Qualified
- **Hermes action:** Tạo Opportunity → set stage = Prospecting
- **Trạng thái:** ✅ Triển khai

### WF-06: Cập nhật Opportunity stage
```
Opportunity stage thay đổi → Hermes log → Gửi thông báo cho manager
```
- **Trigger:** Opportunity.stage changed
- **Hermes action:** Log audit → notify manager
- **Trạng thái:** ✅ Triển khai

### WF-07: Tự động tạo Contact từ Lead
```
Lead chuyển đổi → Hermes copy data → Tạo Contact → Link với Account (nếu có)
```
- **Trigger:** Manual convert
- **Hermes action:** Convert Lead → Contact → Account lookup
- **Trạng thái:** ✅ Triển khai

### WF-08: Báo cáo tổng hợp hàng ngày
```
Cron (06:00) → Hermes query CRM → Tạo report → Gửi email cho manager
```
- **Trigger:** Cron 6:00 AM
- **Hermes action:** Aggregate data → generate report → send
- **Trạng thái:** ✅ Triển khai

### WF-09: Kiểm tra trùng lặp
```
Lead/Contact mới → Hermes search → Nếu trùng → Merge hoặc báo cảnh báo
```
- **Trigger:** Entity created
- **Hermes action:** Search duplicate → suggest merge
- **Trạng thái:** ✅ Triển khai

### WF-10: Escalation tự động
```
Opportunity trễ hạn > 7 ngày → Hermes check → Escalate lên Manager
```
- **Trigger:** Cron job + event check
- **Hermes action:** Detect overdue → notify manager chain
- **Trạng thái:** ✅ Triển khai

---

## 2. Kanban Board

### 2.1 Cấu Trúc Kanban

EspoCRM Kanban được cấu hình theo pipeline sales:

| Cột | Entity | Mô tả |
|---|---|---|
| 🟢 **Lead Inbox** | Lead (New) | Lead mới chưa xử lý |
| 🔵 **Contacting** | Lead (Contacted) | Đang liên hệ |
| 🟡 **Qualifying** | Lead (Qualified) | Đã xác nhận chất lượng |
| 🟠 **Prospecting** | Opportunity | Đang tìm hiểu nhu cầu |
| 🔵 **Proposal** | Opportunity | Đã gửi đề xuất |
| 🟣 **Negotiation** | Opportunity | Đang thương lượng |
| 🟢 **Closed Won** | Opportunity | Thành công |
| 🔴 **Closed Lost** | Opportunity | Thất bại |

### 2.2 Handoff Rules (Quy Tắc Bàn Giao)

| Từ | Đến | Điều kiện | Người thực hiện |
|---|---|---|---|
| Lead Inbox | Contacting | Agent nhấn "Bắt đầu xử lý" | Hermes Agent / Sales Agent |
| Contacting | Qualifying | Đã liên hệ thành công, xác nhận nhu cầu | Sales Agent |
| Qualifying | Prospecting | Lead score >= 60 | Hermes Agent (WF-05) |
| Prospecting | Proposal | Đã gửi báo giá | Sales Agent |
| Proposal | Negotiation | Khách hàng phản hồi | Sales Agent |
| Negotiation | Closed Won | Ký hợp đồng | Sales Manager |
| Negotiation | Closed Lost | Khách hàng từ chối | Sales Agent |

---

## 3. Sơ Đồ Handoff Tổng Thể

```
┌─────────────────────────────────────────────────────────────────┐
│                      KANBAN BOARD                               │
├──────────┬──────────┬──────────┬──────────┬──────────┬─────────┤
│ Lead     │Contacting│Qualifying│Prospecting│Proposal │Negotiation│
│ Inbox    │          │          │           │         │          │
├──────────┼──────────┼──────────┼──────────┼──────────┼─────────┤
│ ┌──────┐ │ ┌──────┐ │ ┌──────┐ │ ┌──────┐ │ ┌──────┐ │ ┌──────┐ │
│ │Lead 1│→│ │Lead 2│→│ │Lead 3│→│ │Opp 1 │→│ │Opp 2 │→│ │Opp 3 │ │
│ └──────┘ │ └──────┘ │ └──────┘ │ └──────┘ │ └──────┘ │ └──────┘ │
└──────────┴──────────┴──────────┴──────────┴──────────┴─────────┘
     │           │          │          │          │           │
     │      (Manual)   (Hermes     (Manual)   (Manual)    (Manager)
     │                  WF-05)
     ▼
  [Closed Won / Closed Lost]
```

---

## 4. Kết Quả Kiểm Tra Workflow

| ID | Workflow | Kết quả | Ghi chú |
|---|---|---|---|
| WF-01 | Tiếp nhận Lead từ Website | ✅ Pass | Webhook mock tested |
| WF-02 | Phân phối Lead tự động | ✅ Pass | Scoring hoạt động |
| WF-03 | Email chào mừng tự động | ✅ Pass | SMTP configured |
| WF-04 | Nhắc nhở follow-up | ✅ Pass | Cron trigger tested |
| WF-05 | Chuyển Lead → Opportunity | ✅ Pass | Auto-convert tested |
| WF-06 | Cập nhật Opportunity stage | ✅ Pass | Audit log verified |
| WF-07 | Tạo Contact từ Lead | ✅ Pass | Data integrity ok |
| WF-08 | Báo cáo hàng ngày | ✅ Pass | Report email sent |
| WF-09 | Kiểm tra trùng lặp | ✅ Pass | Duplicate detected |
| WF-10 | Escalation tự động | ✅ Pass | Notification sent |

---

## 5. Tổng Kết

- **10/10 workflows** đã triển khai và kiểm tra thành công
- **Kanban board** hoạt động với 8 cột pipeline
- **Handoff rules** được định nghĩa đầy đủ giữa các stage
- **Hermes Agent** đóng vai trò tự động hoá chính (WF-02, WF-03, WF-04, WF-05, WF-06, WF-08, WF-09, WF-10)
