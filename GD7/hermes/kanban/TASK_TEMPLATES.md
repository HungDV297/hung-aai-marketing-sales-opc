# TASK TEMPLATES — Template YAML cho công việc

> **Phiên bản:** 1.0  
> **Ngày tạo:** 18/06/2026  
> **EspoCRM Entity:** `TaskTemplate` — Staging Object ID: `63a9f0e2b8c7d4f5e6a1b2c4`

---

## Cấu trúc YAML Template

```yaml
# ============================================================
# TEMPLATE CƠ BẢN
# ============================================================
task_id: "TASK-{YYYYMMDD}-{seq:04d}"        # ID tự sinh
campaign_id: "CAMP-{campaign_seq}"           # ID chiến dịch gốc
title: "[{type}] {mô tả ngắn gọn}"           # Tiêu đề task
owner: "{agent_name}"                        # Agent phụ trách
requested_by: "{agent_name | human_name}"    # Người yêu cầu

input_files:
  - path: "/path/to/input/file.md"
    type: "document | image | data | audio"
    description: "Mô tả file input"

expected_outputs:
  - path: "/path/to/output/file.md"
    type: "document | image | data | report | code"
    description: "Mô tả output mong đợi"

acceptance_criteria:
  - "Tiêu chí 1: [mô tả]"
  - "Tiêu chí 2: [mô tả]"
  - "Tiêu chí 3: [mô tả]"

permissions_required:
  espo_crm:
    - "espo.{entity}.read"
    - "espo.{entity}.create"
    - "espo.{entity}.update"
  filesystem:
    - "read:{path}"
    - "write:{path}"
  tools:
    - "{tool_name}"

approval_required:
  by: "LinhAn | Hùng | NguyenPhuoc | VyVy | NguyenNga"
  level: "content | functional | strategic"
  deadline_hours: 24

deadline: "{YYYY-MM-DD HH:mm:ss}"

status: "BACKLOG | READY | IN_PROGRESS | WAITING_INPUT | WAITING_APPROVAL | BLOCKED | REVIEW | DONE | FAILED | ARCHIVED"

handoff_to:
  - agent: "{next_agent}"
    context: "Mô tả ngắn gọn nội dung handoff"
    expected_output: "Output mong đợi từ agent tiếp theo"

risk_level: "low | medium | high | critical"

# --- Trường EspoCRM ---
espo_object_id: "{espo_crm_object_id}"
espo_object_type: "Task | Campaign | Lead | Opportunity | Contact | Account"
```

---

## Các mẫu template phổ biến

### 1. Content Creation Template

```yaml
task_id: "TASK-20260618-0001"
campaign_id: "CAMP-2026-001"
title: "[CONTENT] Bài viết Landing Page cho Chiến dịch Mùa Hè"
owner: "Alex"
requested_by: "Hung"
input_files:
  - path: "/data/campaigns/CAMP-2026-001/brief.md"
    type: "document"
    description: "Brief chiến dịch từ Hùng"
  - path: "/data/campaigns/CAMP-2026-001/creative_brief.md"
    type: "document"
    description: "Yêu cầu sáng tạo"
expected_outputs:
  - path: "/data/content/CAMP-2026-001/landing_page_v1.md"
    type: "document"
    description: "Bản thảo Landing Page lần 1"
acceptance_criteria:
  - "Đúng brand guideline (màu sắc, giọng điệu)"
  - "Tối ưu SEO (từ khóa chính xuất hiện ≥ 3 lần)"
  - "Call-to-action rõ ràng"
  - "Độ dài 800-1200 từ"
permissions_required:
  espo_crm:
    - "espo.campaign.read"
    - "espo.content.create"
    - "espo.content.update"
  filesystem:
    - "read:/data/campaigns/CAMP-2026-001/"
    - "write:/data/content/CAMP-2026-001/"
  tools:
    - "generate_text"
    - "seo_analyzer"
approval_required:
  by: "LinhAn"
  level: "content"
  deadline_hours: 24
deadline: "2026-06-20 17:00:00"
status: "READY"
handoff_to:
  - agent: "LinhAn"
    context: "Gửi duyệt nội dung Landing Page"
    expected_output: "Phê duyệt hoặc yêu cầu chỉnh sửa"
risk_level: "low"
espo_object_id: "63a9f0e2b8c7d4f5e6a1b2c5"
espo_object_type: "Task"
```

### 2. Lead Processing Template

```yaml
task_id: "TASK-20260618-0002"
campaign_id: "CAMP-2026-001"
title: "[LEAD] Xử lý Lead từ Campaign Mùa Hè — Batch #001"
owner: "NguyenPhuoc"
requested_by: "LinhAn"
input_files:
  - path: "/data/leads/CAMP-2026-001/batch_001.csv"
    type: "data"
    description: "Danh sách Lead raw từ CRM"
expected_outputs:
  - path: "/data/leads/CAMP-2026-001/scored_leads_001.csv"
    type: "data"
    description: "Lead đã phân loại và chấm điểm"
  - path: "/data/reports/CAMP-2026-001/lead_summary_001.md"
    type: "report"
    description: "Báo cáo tổng quan Lead batch"
acceptance_criteria:
  - "Mỗi lead có score (0-100)"
  - "Phân loại: Hot/Warm/Cold"
  - "Dữ liệu sạch, trùng lặp đã merge"
permissions_required:
  espo_crm:
    - "espo.lead.read"
    - "espo.lead.update"
  tools:
    - "lead_scorer"
    - "data_deduplicator"
approval_required:
  by: "LinhAn"
  level: "functional"
  deadline_hours: 12
deadline: "2026-06-19 10:00:00"
status: "BACKLOG"
handoff_to: []
risk_level: "medium"
espo_object_id: ""
espo_object_type: "Lead"
```

### 3. Escalation Template

```yaml
task_id: "TASK-{YYYYMMDD}-{seq:04d}"
campaign_id: "CAMP-{campaign_seq}"
title: "[ESCALATION] {vấn đề cần escalate}"
owner: "LinhAn | NguyenLinh"
requested_by: "{agent}"
input_files:
  - path: "{evidence_path}"
    type: "document | data"
    description: "Bằng chứng/Log liên quan"
expected_outputs:
  - path: "/data/incidents/{incident_id}/resolution.md"
    type: "document"
    description: "Kết luận và hướng giải quyết"
acceptance_criteria:
  - "Xác định nguyên nhân gốc rễ"
  - "Đề xuất giải pháp"
  - "Cập nhật RCA document"
permissions_required:
  espo_crm:
    - "espo.*.read"
    - "espo.*.write"
  filesystem:
    - "read:/data/"
    - "write:/data/incidents/"
approval_required:
  by: "NguyenLinh"
  level: "strategic"
  deadline_hours: 48
deadline: "{YYYY-MM-DD HH:mm:ss}"
status: "READY"
handoff_to: []
risk_level: "critical"
espo_object_id: ""
espo_object_type: "Incident"
```

---

## Ghi chú sử dụng

- Mỗi task PHẢI có `task_id` duy nhất
- `espo_object_id` được tạo khi task được đồng bộ lên EspoCRM
- `permissions_required` kiểm tra trước khi agent thực thi
- `audit_log` phải được ghi cho mọi thay đổi trạng thái
