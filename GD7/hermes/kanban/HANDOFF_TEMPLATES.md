# HANDOFF TEMPLATES — Template YAML cho bàn giao công việc

> **Phiên bản:** 1.0  
> **Ngày tạo:** 18/06/2026  
> **EspoCRM Entity:** `HandoffLog` — Staging Object ID: `63a9f0e2b8c7d4f5e6a1b2c6`

---

## Cấu trúc YAML Handoff

```yaml
# ============================================================
# HANDOFF TEMPLATE CƠ BẢN
# ============================================================
handoff_id: "HO-{YYYYMMDD}-{seq:04d}"       # ID tự sinh
from_agent: "{agent_name}"                   # Agent bàn giao
to_agent: "{agent_name}"                     # Agent nhận
task_id: "TASK-{YYYYMMDD}-{seq:04d}"        # ID task gốc
campaign_id: "CAMP-{campaign_seq}"           # ID chiến dịch

context: >
  Mô tả ngữ cảnh bàn giao:
  - Công việc đã làm được gì
  - Công việc còn lại
  - Lưu ý đặc biệt
  - Trạng thái hiện tại

input_files:
  - path: "/path/to/file.md"
    type: "document | image | data"
    description: "File bàn giao"

expected_output:
  path: "/path/to/output.md"
  type: "document | data | report"
  description: "Output mong đợi từ agent nhận"

acceptance_criteria:
  - "Tiêu chí 1: [mô tả]"
  - "Tiêu chí 2: [mô tả]"

approval_status: "pending | approved | rejected"
  approved_by: "LinhAn | Hùng"
  approved_at: "{YYYY-MM-DD HH:mm:ss}"
  notes: "Ghi chú phê duyệt"

# --- Phân loại dữ liệu ---
data_classification: "internal | confidential | restricted | public"

# --- EspoCRM ---
espo_object_id: "{espo_crm_object_id}"
espo_object_type: "HandoffLog | Task"
```

---

## Các mẫu Handoff phổ biến

### 1. Content → Review Handoff

```yaml
handoff_id: "HO-20260618-0001"
from_agent: "Alex"
to_agent: "LinhAn"
task_id: "TASK-20260618-0001"
campaign_id: "CAMP-2026-001"
context: >
  Bàn giao nội dung Landing Page Chiến dịch Mùa Hè.
  - Đã viết xong bản thảo v1
  - Đã optimize SEO cơ bản
  - Cần LinhAn review giọng điệu và brand consistency
  - Chưa có hình ảnh (đang chờ Thao)
input_files:
  - path: "/data/content/CAMP-2026-001/landing_page_v1.md"
    type: "document"
    description: "Bản thảo Landing Page v1"
expected_output:
  path: "/data/content/CAMP-2026-001/landing_page_v1_reviewed.md"
  type: "document"
  description: "Bản thảo đã review kèm feedback"
acceptance_criteria:
  - "Feedback được ghi rõ trong file (dùng comment block)"
  - "Xác nhận approve hoặc yêu cầu sửa"
approval_status: "pending"
data_classification: "internal"
espo_object_id: ""
espo_object_type: "HandoffLog"
```

### 2. Lead → Sales Handoff

```yaml
handoff_id: "HO-20260618-0002"
from_agent: "NguyenPhuoc"
to_agent: "VyVy"
task_id: "TASK-20260618-0002"
campaign_id: "CAMP-2026-001"
context: >
  Bàn giao danh sách MQL từ Campaign Mùa Hè.
  - 25 MQL, tất cả đã được score > 70
  - Ưu tiên top 5 lead có score cao nhất
  - Đã enrichment đầy đủ thông tin
  - Cần VyVy follow-up trong vòng 48h
input_files:
  - path: "/data/leads/CAMP-2026-001/mql_list_001.csv"
    type: "data"
    description: "Danh sách MQL đã phân loại"
  - path: "/data/leads/CAMP-2026-001/mql_enrichment_001.json"
    type: "data"
    description: "Dữ liệu enrichment cho từng MQL"
expected_output:
  path: "/data/sales/CAMP-2026-001/followup_plan_001.md"
  type: "document"
  description: "Kế hoạch follow-up chi tiết"
acceptance_criteria:
  - "Mỗi MQL có ít nhất 1 touch point được lên lịch"
  - "Priority matrix được thiết lập"
approval_status: "approved"
  approved_by: "LinhAn"
  approved_at: "2026-06-19 09:00:00"
  notes: "Đồng ý bàn giao, tập trung vào top 5 MQL"
data_classification: "confidential"
espo_object_id: ""
espo_object_type: "HandoffLog"
```

### 3. Opportunity → Onboarding Handoff

```yaml
handoff_id: "HO-20260618-0003"
from_agent: "VyVy"
to_agent: "NguyenNga"
task_id: "TASK-20260618-0005"
campaign_id: "CAMP-2026-001"
context: >
  Bàn giao khách hàng đã ký hợp đồng.
  - Opp ID: OPP-2026-001 (Công ty ABC)
  - Ngày ký: 18/06/2026
  - Gói dịch vụ: Premium (12 tháng)
  - Người liên hệ: Nguyễn Văn A (CEO)
  - Ghi chú: KH có yêu cầu đặc biệt về reporting
input_files:
  - path: "/data/opportunities/OPP-2026-001/contract_summary.md"
    type: "document"
    description: "Tóm tắt hợp đồng"
  - path: "/data/opportunities/OPP-2026-001/customer_info.json"
    type: "data"
    description: "Thông tin khách hàng đầy đủ"
expected_output:
  path: "/data/onboarding/OPP-2026-001/welcome_plan.md"
  type: "document"
  description: "Kế hoạch Onboarding cho khách hàng mới"
acceptance_criteria:
  - "Kế hoạch Onboarding được gửi trong 24h"
  - "Tài khoản và quyền truy cập được thiết lập"
approval_status: "pending"
data_classification: "confidential"
espo_object_id: ""
espo_object_type: "HandoffLog"
```

---

## Quy tắc Handoff

1. **Bắt buộc ghi audit log** khi handoff được tạo và khi hoàn thành
2. **Data classification** quyết định quyền truy cập của agent nhận
3. **Task status tự động chuyển** thành `WAITING_INPUT` cho task gốc
4. **EspoCRM ghi nhận** mọi handoff dưới dạng Activity record
