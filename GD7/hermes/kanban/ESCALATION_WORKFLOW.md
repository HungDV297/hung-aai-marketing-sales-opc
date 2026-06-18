# ESCALATION WORKFLOW — Quy trình leo thang xử lý

> **Phiên bản:** 1.0  
> **Ngày tạo:** 18/06/2026  
> **EspoCRM Entity:** `EscalationRule` — Staging Object ID: `63a9f0e2b8c7d4f5e6a1b2c7`

---

## 1. Khi nào cần Escalate?

### a) Technical Block
- Tool/API lỗi > 3 lần thử lại
- Permission denied dù đã có quyền
- Data inconsistency không tự fix được
- Pipeline dependency chưa sẵn sàng > 4h

### b) Business Decision
- Approval quá hạn ( > deadline_hours )
- Yêu cầu thay đổi scope chiến dịch
- Budget/Resource không đủ
- Khách hàng yêu cầu đặc biệt ngoài CRM

### c) Critical Incident
- Data leak / Security breach
- System outage > 30 phút
- Sai sót ảnh hưởng đến nhiều khách hàng
- Lỗi logic có thể gây mất dữ liệu

### d) Human Intervention Required
- Cần ý kiến chuyên môn ngoài phạm vi agent
- Khách hàng yêu cầu nói chuyện với người thật
- Hợp đồng/thỏa thuận cần chữ ký

---

## 2. Cấp độ Escalation

| Level | Mô tả                | Xử lý bởi          | Thời gian phản hồi | Ví dụ                                  |
|-------|----------------------|--------------------|--------------------|----------------------------------------|
| L1    | Tự động xử lý        | Agent hiện tại     | < 1h               | Thử lại API, refresh data              |
| L2    | Escalate nội bộ      | LinhAn             | 4h                 | Phê duyệt nội dung, điều chỉnh scope   |
| L3    | Escalate chiến lược  | Hùng (AAI)         | 24h                | Thay đổi chiến dịch, budget, strategic |
| L4    | Incident Response    | NguyenLinh         | 1h (critical)      | Security breach, data loss, system down |

---

## 3. Format Escalation Message

### Format YAML chuẩn

```yaml
# ============================================================
# ESCALATION MESSAGE
# ============================================================
escalation_id: "ESC-{YYYYMMDD}-{seq:04d}"
timestamp: "{YYYY-MM-DD HH:mm:ss}"
level: "L2 | L3 | L4"
escalated_by:
  agent: "{agent_name}"
  role: "{role}"
escalated_to:
  agent: "LinhAn | Hùng | NguyenLinh"
  role: "{role}"

context:
  task_id: "TASK-{YYYYMMDD}-{seq:04d}"
  campaign_id: "CAMP-{campaign_seq}"
  current_status: "{current_kanban_state}"
  duration_in_state: "{hours}h"
  retry_count: "{number}"

reason:
  category: "technical | business | security | process"
  summary: "Mô tả ngắn gọn lý do escalate"
  detail: >
    Mô tả chi tiết vấn đề.
    - Bước đã thử
    - Kết quả
    - Error message (nếu có)

evidence:
  - type: "log | screenshot | data_snapshot"
    path: "/path/to/evidence"
    description: "Mô tả evidence"

impact:
  scope: "single_task | campaign | multi_campaign | system"
  urgency: "low | medium | high | critical"
  description: "Mô tả ảnh hưởng nếu không xử lý kịp"

requested_action:
  - "Yêu cầu hành động 1"
  - "Yêu cầu hành động 2"

# --- EspoCRM ---
espo_object_id: "{espo_crm_object_id}"
espo_object_type: "Escalation"
```

### Ví dụ Escalation Message

```yaml
escalation_id: "ESC-20260618-0001"
timestamp: "2026-06-18 14:30:00"
level: "L2"
escalated_by:
  agent: "Alex"
  role: "Content Creator"
escalated_to:
  agent: "LinhAn"
  role: "Marketing Manager"
context:
  task_id: "TASK-20260618-0001"
  campaign_id: "CAMP-2026-001"
  current_status: "WAITING_APPROVAL"
  duration_in_state: "30h"
  retry_count: 2
reason:
  category: "process"
  summary: "Approval content Landing Page quá hạn 6h"
  detail: >
    Nội dung Landing Page đã gửi duyệt từ 30h trước.
    Đã remind 2 lần nhưng chưa có phản hồi.
    Deadline chiến dịch đang đến gần.
    Cần LinhAn review gấp để kịp tiến độ.
evidence:
  - type: "log"
    path: "/data/audit/logs/CAMP-2026-001/task_0001_approval.log"
    description: "Log gửi duyệt và reminder"
impact:
  scope: "campaign"
  urgency: "high"
  description: "Chậm approval ảnh hưởng đến lịch xuất bản toàn chiến dịch"
requested_action:
  - "Review và approve/reject nội dung trong vòng 4h"
  - "Nếu cần sửa, gửi feedback chi tiết"
espo_object_id: ""
espo_object_type: "Escalation"
```

---

## 4. Quy trình Escalation

```
1. Phát hiện vấn đề
   ↓
2. Thử tự động (L1) — tối đa 3 lần
   ↓ (thất bại)
3. Tạo Escalation Message với đầy đủ evidence
   ↓
4. Xác định cấp độ escalate (L2/L3/L4)
   ↓
5. Gửi escalate:
   - Ghi audit log
   - Gửi notification đến agent đích
   - Cập nhật task status → BLOCKED (kèm lý do)
   ↓
6. Agent đích phản hồi trong SLA
   ↓
7. Giải quyết:
   - Thành công: Cập nhật task → IN_PROGRESS
   - Không giải quyết được: Escalate lên cấp cao hơn
   ↓
8. Ghi RCA (Root Cause Analysis)
```

## 5. Audit Log yêu cầu cho Escalation

- `timestamp`, `agent_id`, `escalation_id`, `level`
- `reason_category`, `reason_summary`
- `resolution`, `resolution_time_hours`
- `espo_escalation_id`
