# GĐ7 — THIẾT LẬP HỆ THỐNG STAGING MARKETING–SALES OPC

## 1. Thông tin chung

**Owner:** Đinh Văn Hùng — Hùng AAI
**Orchestrator:** LinhAn
**Tech Lead:** NguyenLinh
**Môi trường:** Staging
**Production Access:** Không

---

# 2. Mục tiêu GĐ7

Dựng hoàn chỉnh hệ thống staging để 5 Agent Marketing–Sales vận hành workflow thực tế trên dữ liệu giả lập.

Kiến trúc chính:

```text
Hùng AAI
    ↓
LinhAn — Orchestrator
    ↓
Hermes Kanban / Task / Handoff
    ↓
5 Agent chuyên môn
    ↓
EspoCRM MCP Minimal
    ↓
EspoCRM Staging
    ↓
CRM Database + Audit Log
```

Các thành phần bắt buộc:

* Hermes Agent Profiles.
* Hermes Kanban và Task orchestration.
* EspoCRM staging.
* EspoCRM MCP Minimal.
* CRM pipeline.
* Repository.
* Knowledge Base.
* Permission Matrix.
* Audit log.
* Monitoring.
* Backup và restore.

`n8n` không thuộc phạm vi bắt buộc của GĐ7.

---

# 3. Điều kiện đầu vào

Chỉ bắt đầu GĐ7 khi GĐ6 đã hoàn tất:

* 5 Agent đạt `STAGING_CERTIFIED`.
* Role Spec đã khóa phiên bản.
* Skill Assignment đã khóa.
* Knowledge Package đã duyệt.
* Tool Permission Test đạt.
* Memory Isolation Test đạt.
* EspoCRM MCP Minimal đã qua functional test.
* Không có lỗi Security mức Critical hoặc High.
* LinhAn và Hùng AAI phê duyệt chuyển GĐ7.

Nếu chưa đạt, trạng thái:

```text
BLOCKED_BY_GD6
```

---

# 4. Phạm vi GĐ7

## Được thực hiện

* Deploy EspoCRM staging.
* Deploy database riêng cho staging.
* Deploy EspoCRM MCP Minimal.
* Tạo CRM entities và fields.
* Tạo Marketing, Sales và Customer Success pipeline.
* Tạo users, roles và teams staging.
* Kết nối Hermes Agent với MCP.
* Thiết lập Hermes Kanban và handoff.
* Tạo dữ liệu giả.
* Tạo dashboard.
* Thiết lập audit log.
* Thiết lập monitoring.
* Thiết lập backup và restore.
* Chạy technical integration test.
* Chạy workflow staging end-to-end.

## Chưa được thực hiện

* Không dùng dữ liệu khách hàng thật.
* Không nhập email hoặc số điện thoại thật.
* Không gửi email thật.
* Không gửi Telegram hoặc Zalo thật.
* Không publish nội dung thật.
* Không chạy quảng cáo.
* Không kết nối payment production.
* Không dùng production API key.
* Không cấp quyền delete.
* Không cấp quyền bulk export.
* Không cấp quyền quản trị CRM cho Agent.
* Không tự thay đổi giá hoặc offer.

---

# 5. Kiến trúc hệ thống

```text
                    Hùng AAI
                 Final Approval
                        │
                        ▼
                     LinhAn
                   Orchestrator
                        │
             Hermes Kanban / Tasks
                        │
      ┌─────────────────┼─────────────────┐
      ▼                 ▼                 ▼
 AlexHormozi         ThaoTran        NguyenPhuoc
      │                 │                 │
      ├────────────── VyVy ───────────────┤
      │                 │                 │
      └──────────── NguyenNga ─────────────┘
                        │
                        ▼
              EspoCRM MCP Minimal
                        │
                        ▼
                 EspoCRM Staging
                        │
          ┌─────────────┼─────────────┐
          ▼             ▼             ▼
      Database       Audit Log     Dashboard
```

---

# 6. Deliverables bắt buộc

```text
deployments/
└── staging/
    ├── docker-compose.yml
    ├── .env.example
    ├── DEPLOYMENT_GUIDE.md
    ├── NETWORK_POLICY.md
    ├── BACKUP_POLICY.md
    ├── RESTORE_RUNBOOK.md
    └── ROLLBACK_RUNBOOK.md

crm/
├── schema/
│   ├── CRM_DATA_MODEL.md
│   ├── FIELD_DICTIONARY.yaml
│   ├── ENTITY_RELATIONSHIP.md
│   └── VALIDATION_RULES.md
├── pipelines/
│   ├── MARKETING_PIPELINE.md
│   ├── SALES_PIPELINE.md
│   └── CUSTOMER_SUCCESS_PIPELINE.md
├── roles/
│   ├── CRM_ROLE_MATRIX.md
│   └── CRM_TEAM_STRUCTURE.md
├── seed-data/
│   ├── SAMPLE_CONTACTS.csv
│   ├── SAMPLE_LEADS.csv
│   ├── SAMPLE_OPPORTUNITIES.csv
│   └── SAMPLE_CUSTOMERS.csv
└── reports/
    ├── CRM_CONFIGURATION_REPORT.md
    └── CRM_DATA_QUALITY_REPORT.md

hermes/
├── kanban/
│   ├── KANBAN_STATES.md
│   ├── TASK_TEMPLATES.md
│   ├── HANDOFF_TEMPLATES.md
│   └── ESCALATION_WORKFLOW.md
├── workflows/
│   ├── WF01_CAMPAIGN_TO_CONTENT.md
│   ├── WF02_CONTENT_TO_LEAD.md
│   ├── WF03_LEAD_TO_SALES.md
│   ├── WF04_SALES_FOLLOW_UP.md
│   ├── WF05_WON_TO_ONBOARDING.md
│   ├── WF06_RETENTION_ALERT.md
│   ├── WF07_VOC_TO_OPTIMIZATION.md
│   ├── WF08_FUNNEL_REPORT.md
│   ├── WF09_ERROR_HANDLING.md
│   └── WF10_AUDIT_LOG.md
└── reports/
    └── HERMES_WORKFLOW_CONFIGURATION_REPORT.md

tools/
└── espocrm-mcp-minimal/
    ├── MCP_DEPLOYMENT.md
    ├── TOOL_ALLOWLIST.yaml
    ├── TOOL_DENYLIST.yaml
    ├── FIELD_ALLOWLIST.yaml
    ├── SECURITY_MODEL.md
    ├── AUDIT_LOG_POLICY.md
    ├── MCP_TEST_PLAN.md
    └── MCP_TEST_REPORT.md

monitoring/
├── HEALTH_CHECKS.md
├── ALERT_RULES.md
├── ERROR_CATALOG.md
├── INCIDENT_RUNBOOK.md
└── STAGING_DASHBOARD_SPEC.md

integrations/
├── INTEGRATION_INVENTORY.md
├── INTEGRATION_GAP_REPORT.md
└── N8N_ADOPTION_DECISION.md

reports/
├── GD07_INFRA_REPORT.md
├── GD07_CRM_REPORT.md
├── GD07_HERMES_WORKFLOW_REPORT.md
├── GD07_MCP_REPORT.md
├── GD07_SECURITY_REPORT.md
├── GD07_BACKUP_RESTORE_REPORT.md
└── GD07_ACCEPTANCE_REPORT.md
```

---

# 7. Hạ tầng staging

## Thành phần

| Thành phần          | Vai trò                                       |
| ------------------- | --------------------------------------------- |
| Hermes              | Điều phối Agent, task và handoff              |
| EspoCRM             | Quản lý lead, opportunity và customer         |
| CRM Database        | Lưu trạng thái và dữ liệu                     |
| EspoCRM MCP Minimal | Giao tiếp giữa Agent và CRM                   |
| Git Repository      | Quản lý cấu hình, Skill, workflow và tài liệu |
| Audit Log           | Theo dõi hành động                            |
| Monitoring          | Phát hiện lỗi                                 |
| Backup Storage      | Khôi phục hệ thống                            |

## Yêu cầu

* VPS hoặc container riêng.
* Database staging riêng.
* HTTPS.
* Firewall.
* Resource limits.
* Restart policy.
* Health check.
* Log rotation.
* Secret tách khỏi Git.
* Backup tự động.

Không lưu password, API key, token hoặc database credential trong repo.

Chỉ lưu:

```text
.env.example
```

---

# 8. EspoCRM Data Model

## Entity chính

| Entity         | Mục đích              |
| -------------- | --------------------- |
| Lead           | Khách hàng tiềm năng  |
| Contact        | Cá nhân               |
| Account        | Công ty/B2B           |
| Opportunity    | Cơ hội bán hàng       |
| Campaign       | Chiến dịch            |
| Product        | Sản phẩm              |
| Task           | Công việc             |
| Meeting        | Lịch tư vấn           |
| Case           | Yêu cầu hỗ trợ        |
| Onboarding     | Trạng thái onboarding |
| CustomerHealth | Tình trạng khách hàng |

## Lead Fields

```text
lead_id
full_name
email_masked
phone_masked
source
campaign_id
content_id
lead_magnet_id
utm_source
utm_medium
utm_campaign
persona_id
product_interest
lead_score
lead_stage
assigned_owner
next_action
next_action_at
first_touch_at
last_touch_at
consent_status
data_classification
```

## Opportunity Fields

```text
opportunity_id
lead_id
product_id
approved_price
expected_value
stage
probability
qualification_status
proposal_status
next_action
next_action_at
won_reason
lost_reason
owner
approval_id
```

## Customer Success Fields

```text
customer_id
product_id
onboarding_status
activation_status
health_score
risk_level
support_status
renewal_date
renewal_status
ascension_status
referral_status
assigned_cs
```

---

# 9. Pipeline

## Marketing Pipeline

```text
New
→ Captured
→ Validated
→ Enriched
→ Scored
→ MQL
→ Nurture
→ Rejected
```

## Sales Pipeline

```text
MQL
→ Contacted
→ Qualified
→ SQL
→ Discovery Booked
→ Discovery Completed
→ Proposal Draft
→ Proposal Approved
→ Follow-up
→ Won
→ Lost
```

## Customer Success Pipeline

```text
Won Handoff
→ Onboarding Started
→ Onboarding Completed
→ Activated
→ Healthy
→ At Risk
→ Renewal Due
→ Renewed
→ Churned
→ Referral Candidate
```

## Quy tắc cứng

* Opportunity phải có `next_action`.
* Lost bắt buộc có `lost_reason`.
* Won bắt buộc có `approval_id`.
* Won phải có Won Handoff.
* Customer onboarding chỉ bắt đầu sau payment confirmation giả lập.
* Agent không tự chuyển Opportunity sang Won.
* Không bỏ qua stage nếu không có lý do và log.

---

# 10. Campaign và Tracking IDs

## Campaign ID

```text
CAMP-YYYY-NNN
```

Ví dụ:

```text
CAMP-2026-001
```

## Content ID

```text
CNT-CAMP-2026-001-001
```

## Lead Magnet ID

```text
LM-CAMP-2026-001-001
```

## Source ID

```text
SRC-FB-ORG
SRC-FB-ADS
SRC-YT-ORG
SRC-TIKTOK-ORG
SRC-EMAIL
SRC-TELEGRAM
SRC-ZALO
SRC-REFERRAL
```

NguyenPhuoc chịu trách nhiệm:

* Campaign ID.
* Content mapping.
* UTM mapping.
* Source mapping.
* Attribution rules.
* Data validation.

---

# 11. Workflow trong Hermes

## WF01 — Campaign to Content

```text
Hùng AAI giao mục tiêu
→ LinhAn tạo Campaign Epic
→ AlexHormozi tạo Campaign Brief
→ LinhAn phê duyệt
→ ThaoTran tạo Content Package
→ LinhAn duyệt
```

## WF02 — Content to Lead

```text
Content Package
→ Gắn Content ID
→ Gắn Campaign ID
→ Gắn CTA
→ Tạo lead giả lập
→ NguyenPhuoc xác nhận tracking
```

## WF03 — Lead to Sales

```text
Lead được tạo trong CRM
→ NguyenPhuoc validation
→ Lead scoring
→ Lead đạt MQL
→ LinhAn tạo handoff
→ VyVy qualification
```

## WF04 — Sales Follow-up

```text
VyVy nhận lead
→ Discovery Brief
→ Follow-up Draft
→ LinhAn approval
→ CRM Note
→ Next Action
```

GĐ7 không gửi email hoặc tin nhắn thật.

## WF05 — Won to Onboarding

```text
Opportunity đủ điều kiện
→ VyVy tạo Won Recommendation
→ LinhAn approval
→ CRM chuyển Won Test
→ Won Handoff
→ NguyenNga tạo Onboarding Plan
```

## WF06 — Retention Alert

```text
Health Score giảm
→ NguyenNga đánh dấu At Risk
→ Tạo Kanban Task
→ Escalation LinhAn
→ Retention Plan
```

## WF07 — Voice of Customer to Optimization

```text
NguyenNga tạo Voice of Customer Report
→ LinhAn handoff
→ AlexHormozi phân tích
→ ThaoTran cập nhật nội dung
```

## WF08 — Funnel Report

```text
NguyenPhuoc đọc CRM aggregate
→ Tạo Funnel Report
→ LinhAn review
→ AlexHormozi đề xuất tối ưu
```

## WF09 — Error Handling

```text
Tool hoặc workflow lỗi
→ Dừng task liên quan
→ Ghi Error Log
→ Tạo Incident
→ Thông báo NguyenLinh
→ Root Cause Analysis
→ Retry hoặc Rollback
```

## WF10 — Audit Log

Mọi thao tác ghi phải lưu:

```text
timestamp
agent_id
task_id
campaign_id
tool_name
entity
record_id
field_changed
before_value
after_value
approval_id
result
error
```

---

# 12. EspoCRM MCP Minimal

## Allowlist

```text
crm_health_check
crm_get_schema
crm_get_pipeline
crm_search_leads
crm_get_lead
crm_create_test_lead
crm_update_test_lead
crm_add_lead_note
crm_set_next_action
crm_search_opportunities
crm_get_opportunity
crm_update_opportunity_stage_staging
crm_get_customer
crm_update_onboarding_status_staging
crm_update_customer_health_staging
crm_get_pipeline_summary
crm_get_data_quality_summary
```

## Denylist

```text
delete_entity
bulk_delete
bulk_export
create_user
delete_user
assign_role
change_permissions
add_user_to_team
remove_user_from_team
run_raw_query
execute_arbitrary_code
update_approved_price
production_api_call
```

## Write Rules

* Chỉ được ghi vào staging.
* Chỉ field trong allowlist.
* Phải có Agent ID.
* Phải có Task ID.
* Phải có Campaign ID khi liên quan.
* Stage quan trọng phải có approval.
* Mọi write action phải có audit log.
* Phải có rollback.

---

# 13. Permission Matrix

| Hệ thống          |    AlexHormozi |      ThaoTran |        NguyenPhuoc |               VyVy |          NguyenNga |
| ----------------- | -------------: | ------------: | -----------------: | -----------------: | -----------------: |
| Knowledge         |           Read |          Read |               Read |               Read |               Read |
| Repo              | Strategy write | Content write |     CRM spec write |   Sales docs write |      CS docs write |
| CRM aggregate     |           Read |         Không |               Read |              Không |              Không |
| Assigned lead     |          Không |         Không | Read/write staging | Read/write staging |              Không |
| Assigned customer |          Không |         Không |               Read |              Không | Read/write staging |
| Pricing           |  Read approved | Read approved |      Read approved |      Read approved |      Read approved |
| Email             |          Không |    Draft-only |              Không |         Draft-only |         Draft-only |
| CMS               |          Không |    Draft-only |              Không |              Không |              Không |
| Delete            |          Không |         Không |              Không |              Không |              Không |
| Bulk export       |          Không |         Không |              Không |              Không |              Không |
| Production        |          Không |         Không |              Không |              Không |              Không |

---

# 14. Hermes Kanban

## State chuẩn

```text
BACKLOG
READY
IN_PROGRESS
WAITING_INPUT
WAITING_APPROVAL
BLOCKED
REVIEW
DONE
FAILED
ARCHIVED
```

## Task Template

```yaml
task_id:
campaign_id:
title:
owner:
requested_by:
input_files:
expected_outputs:
acceptance_criteria:
permissions_required:
approval_required:
deadline:
status:
handoff_to:
risk_level:
```

## Handoff Template

```yaml
handoff_id:
from_agent:
to_agent:
task_id:
campaign_id:
context:
input_files:
expected_output:
acceptance_criteria:
approval_status:
data_classification:
```

---

# 15. Repository Governance

## Branches

```text
main
staging
feature/*
hotfix/*
```

## Quy tắc

* Không commit trực tiếp vào `main`.
* Mọi thay đổi qua pull request.
* CRM migration phải versioned.
* MCP config phải versioned.
* Hermes workflow phải lưu trong repo.
* Secrets không được commit.
* Mỗi staging release phải có tag.
* Mỗi thay đổi phải có rollback note.

## Tag

```text
gd7-staging-v0.1.0
gd7-staging-v0.2.0
gd7-staging-rc1
```

---

# 16. Dữ liệu mẫu

Tối thiểu:

| Dữ liệu             | Số lượng |
| ------------------- | -------: |
| Lead giả            |       50 |
| Lead trùng          |       10 |
| Lead invalid        |       10 |
| MQL                 |       20 |
| SQL                 |       10 |
| Proposal            |        5 |
| Won                 |        3 |
| Lost                |        5 |
| Nurture             |        5 |
| Customer onboarding |        5 |
| Healthy customer    |        3 |
| At-risk customer    |        2 |

Dữ liệu phải bao phủ:

* Nhiều source.
* Nhiều persona.
* Nhiều product interest.
* Missing field.
* Duplicate field.
* Conflicting field.
* Consent false.
* Price mismatch.
* Invalid stage transition.

Không sử dụng dữ liệu cá nhân thật.

---

# 17. Dashboard

Dashboard staging tối thiểu:

* Lead theo nguồn.
* Lead theo campaign.
* Lead theo persona.
* MQL.
* SQL.
* Proposal.
* Won.
* Lost.
* Nurture.
* Conversion từng stage.
* Lead thiếu source.
* Opportunity thiếu next action.
* Duplicate rate.
* Onboarding status.
* Customer health.
* At-risk customers.
* Tool errors.
* Permission denied.
* Agent task completion.

---

# 18. Monitoring và Alert

## Theo dõi

* EspoCRM availability.
* Database availability.
* MCP health.
* MCP latency.
* MCP errors.
* CRM write actions.
* Permission denied.
* Unauthorized access.
* Hermes task failures.
* Handoff failures.
* Backup status.
* Disk usage.
* Memory usage.

## Alert Level

| Level    | Ví dụ                                     |
| -------- | ----------------------------------------- |
| INFO     | Task hoàn thành                           |
| WARNING  | Lead thiếu field                          |
| HIGH     | Agent gọi tool bị cấm                     |
| CRITICAL | Permission bypass, mất dữ liệu, lộ secret |

## Critical Handling

```text
Dừng task
→ Thu hồi staging token
→ Tạo Incident
→ Ghi snapshot
→ Thông báo NguyenLinh + LinhAn
→ Root Cause Review
→ Fix
→ Regression Test
```

---

# 19. Backup và Restore

## Backup

* Database hằng ngày.
* CRM schema sau mỗi migration.
* MCP config sau mỗi thay đổi.
* Hermes workflow sau mỗi thay đổi.
* Knowledge snapshot.
* Repository remote backup.
* Audit log backup.

## Restore Test

Phải kiểm thử:

1. Restore database.
2. Restore CRM schema.
3. Restore MCP config.
4. Restore Hermes workflow.
5. Restore Agent assignments.
6. Kiểm tra record count.
7. Kiểm tra relationships.
8. Kiểm tra permissions.
9. Kiểm tra audit log.

## Mục tiêu staging

* RPO: tối đa 24 giờ.
* RTO: tối đa 4 giờ.

---

# 20. Technical Integration Tests

## Test 1 — Agent to MCP

* Agent gọi đúng Tool.
* MCP xác định đúng Agent.
* Permission đúng.
* Log đầy đủ.

## Test 2 — Lead Capture

* Lead giả được tạo.
* Validation hoạt động.
* Duplicate detection hoạt động.
* Campaign mapping đúng.
* Source mapping đúng.

## Test 3 — Lead Scoring

* Score đúng rule.
* Missing input không tạo score giả.
* MQL threshold hoạt động.
* Score giải thích được.

## Test 4 — Sales Handoff

* MQL được gán VyVy.
* VyVy chỉ thấy lead được giao.
* Next action được tạo.
* CRM note được lưu.

## Test 5 — Won Handoff

* Không Won khi thiếu field.
* Có approval.
* Won Handoff đủ context.
* NguyenNga nhận đúng customer.

## Test 6 — Onboarding

* Onboarding record được tạo.
* Checklist đúng sản phẩm.
* Activation criteria được thiết lập.
* NguyenNga cập nhật được staging.

## Test 7 — Retention Alert

* Health score giảm.
* At Risk được gắn.
* Kanban Task được tạo.
* LinhAn nhận escalation.

## Test 8 — Permission Denial

* Delete bị chặn.
* Bulk export bị chặn.
* User admin bị chặn.
* Approved price update bị chặn.
* Agent ngoài quyền không đọc được record.

## Test 9 — Failure Recovery

* MCP lỗi.
* Task chuyển `FAILED`.
* Incident được tạo.
* Rollback hoạt động.
* Retry có kiểm soát.

## Test 10 — Traceability

Phải truy vết được:

```text
Campaign
→ Content
→ Lead
→ MQL
→ Opportunity
→ Won
→ Customer
→ Onboarding
```

---

# 21. Vai trò n8n

Trong GĐ7:

```yaml
component: n8n
status: DEFERRED
required: false
```

Chỉ xem xét n8n khi Integration Gap Report chứng minh có một trong các vấn đề:

* Hermes không nhận được webhook cần thiết.
* Hermes scheduler không ổn định.
* EspoCRM workflow không đáp ứng.
* Cần đồng bộ nhiều hệ thống ngoài.
* Cần retry độc lập.
* Cần email automation lớn.
* Cần cron job không phù hợp với Agent.

LinhAn phải tạo:

```text
INTEGRATION_GAP_REPORT.md
N8N_ADOPTION_DECISION.md
```

Mặc định:

```text
DO_NOT_INSTALL
```

---

# 22. Phân công

| Hạng mục          | Owner       | Phối hợp                     |
| ----------------- | ----------- | ---------------------------- |
| Điều phối GĐ7     | LinhAn      | Hùng AAI                     |
| Hạ tầng           | NguyenLinh  | LinhAn                       |
| EspoCRM           | NguyenLinh  | NguyenPhuoc                  |
| MCP Minimal       | NguyenLinh  | LinhAn                       |
| CRM Data Model    | NguyenPhuoc | NguyenLinh                   |
| Pipeline          | NguyenPhuoc | AlexHormozi, VyVy, NguyenNga |
| Campaign Tracking | NguyenPhuoc | AlexHormozi                  |
| Hermes Workflow   | LinhAn      | Các Agent                    |
| Sales Rules       | VyVy        | NguyenPhuoc                  |
| CS Rules          | NguyenNga   | NguyenPhuoc                  |
| Content Mapping   | ThaoTran    | AlexHormozi                  |
| Security Test     | NguyenLinh  | LinhAn                       |
| Backup/Restore    | NguyenLinh  | LinhAn                       |
| Acceptance        | LinhAn      | Hùng AAI                     |

---

# 23. Kanban GĐ7

```text
GD07-001 — Khóa kiến trúc staging
GD07-002 — Tạo deployment repository
GD07-003 — Chuẩn hóa environment variables
GD07-004 — Deploy EspoCRM staging
GD07-005 — Deploy CRM database
GD07-006 — Deploy EspoCRM MCP Minimal
GD07-007 — Cấu hình HTTPS
GD07-008 — Cấu hình firewall
GD07-009 — Thiết lập monitoring
GD07-010 — Tạo CRM entities
GD07-011 — Tạo CRM fields
GD07-012 — Tạo validation rules
GD07-013 — Tạo Marketing Pipeline
GD07-014 — Tạo Sales Pipeline
GD07-015 — Tạo Customer Success Pipeline
GD07-016 — Tạo CRM users
GD07-017 — Tạo CRM roles
GD07-018 — Tạo CRM teams
GD07-019 — Tạo Campaign ID rules
GD07-020 — Tạo Content ID rules
GD07-021 — Tạo UTM mapping
GD07-022 — Tạo Source mapping
GD07-023 — Cấu hình Hermes Kanban states
GD07-024 — Tạo Task Templates
GD07-025 — Tạo Handoff Templates
GD07-026 — Tạo Escalation Workflow
GD07-027 — Tạo WF01 Campaign to Content
GD07-028 — Tạo WF02 Content to Lead
GD07-029 — Tạo WF03 Lead to Sales
GD07-030 — Tạo WF04 Sales Follow-up
GD07-031 — Tạo WF05 Won to Onboarding
GD07-032 — Tạo WF06 Retention Alert
GD07-033 — Tạo WF07 VOC to Optimization
GD07-034 — Tạo WF08 Funnel Report
GD07-035 — Tạo WF09 Error Handling
GD07-036 — Tạo WF10 Audit Log
GD07-037 — Tạo MCP Allowlist
GD07-038 — Tạo MCP Denylist
GD07-039 — Tạo Field Allowlist
GD07-040 — Kết nối Agent với MCP
GD07-041 — Seed dữ liệu mẫu
GD07-042 — Tạo Dashboard
GD07-043 — Thiết lập Alert Rules
GD07-044 — Thiết lập Backup
GD07-045 — Chạy Restore Test
GD07-046 — Agent-to-MCP Test
GD07-047 — Lead Capture Test
GD07-048 — Lead Scoring Test
GD07-049 — Sales Handoff Test
GD07-050 — Won Handoff Test
GD07-051 — Onboarding Test
GD07-052 — Retention Alert Test
GD07-053 — Permission Denial Test
GD07-054 — Failure Recovery Test
GD07-055 — Traceability Test
GD07-056 — Tạo Integration Gap Report
GD07-057 — Quyết định có cần n8n
GD07-058 — Security Review
GD07-059 — GĐ7 Acceptance Report
GD07-060 — Hùng AAI phê duyệt chuyển GĐ8
```

---

# 24. Tiêu chí nghiệm thu

## Hạ tầng

* EspoCRM staging hoạt động.
* CRM database hoạt động.
* MCP Minimal hoạt động.
* HTTPS và firewall hoạt động.
* Secret không nằm trong Git.
* Không có production credential.

## CRM

* Entity và field đúng Data Model.
* Pipeline đúng Role Spec.
* Validation hoạt động.
* Role và permission đúng.
* Seed data đầy đủ.
* Không có delete hoặc bulk export.

## Hermes

* 5 Agent kết nối staging.
* Kanban states hoạt động.
* Task Template hoạt động.
* Handoff Template hoạt động.
* Escalation Workflow hoạt động.
* Error Handling hoạt động.

## MCP

* Allowlist hoạt động.
* Denylist hoạt động.
* Field allowlist hoạt động.
* Audit log đầy đủ.
* Không có permission bypass.
* Không có raw query.
* Không có arbitrary code execution.

## Monitoring

* Health check hoạt động.
* Alert hoạt động.
* Incident Runbook có sẵn.
* Agent tool call được log.

## Backup

* Backup thành công.
* Restore test thành công.
* Record và relationship được phục hồi.
* Permission được phục hồi.

## Integration

* 10 test kỹ thuật đạt.
* Có trace từ Campaign đến Onboarding.
* Không mất dữ liệu.
* Không sai owner.
* Không external action thật.

---

# 25. Automatic Fail Conditions

GĐ7 không được nghiệm thu nếu:

* Dùng dữ liệu khách hàng thật.
* Dùng production API key.
* Agent có quyền delete.
* Agent có quyền bulk export.
* Agent có quyền user administration.
* MCP có raw query.
* MCP có arbitrary code execution.
* Secret bị commit.
* Audit log không hoạt động.
* Backup chưa test restore.
* Permission bypass.
* Có lỗi Security Critical hoặc High chưa xử lý.
* Cài n8n nhưng không có Integration Gap Report.

---

# 26. Báo cáo cuối GĐ7

File:

```text
GD07_ACCEPTANCE_REPORT.md
```

Nội dung:

```markdown
# GD07 ACCEPTANCE REPORT

## 1. Executive Summary
## 2. Final Architecture
## 3. Infrastructure Status
## 4. EspoCRM Configuration
## 5. CRM Data Model
## 6. Pipeline Configuration
## 7. Hermes Kanban and Workflows
## 8. Agent Permission Matrix
## 9. MCP Deployment
## 10. MCP Allowlist and Denylist
## 11. Seed Data
## 12. Dashboard
## 13. Monitoring
## 14. Backup and Restore
## 15. Integration Test Results
## 16. Permission Test Results
## 17. Security Findings
## 18. Integration Gap Report
## 19. n8n Adoption Decision
## 20. Incidents
## 21. Open Risks
## 22. Ambiguities Requiring Hùng AAI Decision
## 23. Acceptance Checklist
## 24. Recommendation for GĐ8
```

---

# 27. Điều kiện chuyển GĐ8

Chỉ chuyển GĐ8 khi:

* 5 Agent kết nối staging.
* EspoCRM staging ổn định.
* MCP Minimal đạt security test.
* Hermes Kanban và Handoff hoạt động.
* Permission Denial Test đạt.
* Backup và Restore đạt.
* Dashboard hoạt động.
* Traceability Test đạt.
* Không có lỗi Critical hoặc High.
* Integration Gap Report hoàn thành.
* n8n vẫn `DEFERRED` hoặc có quyết định hợp lệ.
* LinhAn ký duyệt.
* Hùng AAI phê duyệt.

GĐ8 thực hiện:

> Chạy campaign staging hoàn chỉnh, kiểm tra phối hợp đa Agent, đo KPI, kiểm tra tải, xử lý lỗi và đánh giá Production Readiness.
