# GĐ5 — KNOWLEDGE FOUNDATION, TOOL CONNECTION & DEVELOPMENT PROFILES

## 1. Bối cảnh

GĐ0–GĐ4 đã hoàn thành.

Phòng Marketing–Sales OPC hiện có:

* 5 Role Spec chuyên môn.
* 1 Tech Lead: NguyenLinh.
* 27 Skill đã được build/customize.
* 8 Hormozi Skill đã được Việt hóa.
* Compliance Gate.
* CRM schema và EspoCRM operations specification.

Các hạng mục còn thiếu:

* Chưa tạo Hermes profile cho 5 Agent chuyên môn.
* Chưa có Knowledge Base chính thức.
* Chưa gán Skill thực tế cho Agent.
* Chưa build `espocrm-mcp-minimal`.
* Chưa kết nối Tool.
* Chưa có môi trường staging CRM.
* Chưa kiểm thử Skill với Agent thật.

---

# 2. Mục tiêu GĐ5

Xây lớp nền tảng để 5 Agent có đủ:

```text
Identity
+ Role Spec
+ Skill
+ Knowledge
+ Tool
+ Permission
+ Memory Scope
+ Workspace
```

Kết thúc GĐ5, các Agent phải tồn tại trong môi trường Development, có thể:

* Đọc đúng Knowledge được cấp.
* Gọi đúng Skill.
* Sử dụng Tool trong phạm vi giới hạn.
* Tạo đúng output theo Role Spec.
* Không thực hiện hành động production.
* Ghi log và escalation đúng quy định.

GĐ5 chưa thực hiện đào tạo và chứng nhận Agent. Phần đó thuộc GĐ6.

---

# 3. Agent trong phạm vi

| Agent       | Role Code        | Vai trò                             |
| ----------- | ---------------- | ----------------------------------- |
| AlexHormozi | GrowthStrategist | Chiến lược campaign                 |
| ThaoTran    | ContentOps       | Nội dung campaign                   |
| NguyenPhuoc | CRMRevOps        | Dữ liệu lead và pipeline            |
| VyVy        | SalesOps         | Qualification và follow-up          |
| NguyenNga   | CustomerSuccess  | Onboarding và retention             |
| NguyenLinh  | Tech Lead        | CRM, MCP, automation và integration |
| LinhAn      | Orchestrator     | Điều phối, phê duyệt và governance  |

---

# 4. Kiến trúc GĐ5

```text
Nguồn tài liệu thô
        ↓
Knowledge Audit
        ↓
Canonical Knowledge Base
        ↓
Agent Knowledge Packages
        ↓
Hermes Development Profiles
        ↓
Skill Assignment
        ↓
Tool Connection
        ↓
Permission Enforcement
        ↓
Smoke Test
        ↓
GĐ5 Acceptance
```

---

# 5. Phạm vi được phép

## Được thực hiện

* Audit tài liệu hiện có.
* Chuẩn hóa Knowledge.
* Tạo Knowledge Catalog.
* Tạo Knowledge Package cho từng Agent.
* Build `espocrm-mcp-minimal`.
* Tạo EspoCRM staging.
* Tạo Hermes profile Development.
* Gán Skill.
* Gán Knowledge.
* Cấp Tool giới hạn.
* Dùng dữ liệu giả để smoke test.
* Kiểm tra log, permission và escalation.

## Chưa được thực hiện

* Không dùng dữ liệu khách hàng thật.
* Không gửi email hoặc tin nhắn thật.
* Không đăng nội dung thật.
* Không chạy quảng cáo.
* Không tạo hoặc sửa record production.
* Không cấp quyền xóa dữ liệu.
* Không cấp quyền quản trị người dùng CRM.
* Không chạy campaign thật.
* Không chứng nhận Agent production-ready.

---

# 6. Deliverables bắt buộc

```text
knowledge/
├── registry/
│   ├── KNOWLEDGE_MASTER_REGISTRY.yaml
│   ├── KNOWLEDGE_SOURCE_MAP.md
│   ├── KNOWLEDGE_GAP_REPORT.md
│   └── KNOWLEDGE_VERSION_POLICY.md
│
├── canonical/
│   ├── brand/
│   ├── owner-profile/
│   ├── products/
│   ├── personas/
│   ├── customer-journeys/
│   ├── case-studies/
│   ├── compliance/
│   ├── faq/
│   ├── glossary/
│   └── operations/
│
├── agent-packages/
│   ├── alex-hormozi/
│   ├── thao-tran/
│   ├── nguyen-phuoc/
│   ├── vy-vy/
│   └── nguyen-nga/
│
└── evaluations/
    ├── retrieval-tests/
    ├── conflict-tests/
    ├── stale-data-tests/
    └── source-attribution-tests/

tools/
├── registry/
│   ├── TOOL_MASTER_REGISTRY.yaml
│   ├── TOOL_PERMISSION_MATRIX.md
│   └── TOOL_RISK_REGISTER.md
│
├── espocrm-mcp-minimal/
│   ├── TOOL_SPEC.md
│   ├── SECURITY_MODEL.md
│   ├── API_USER_POLICY.md
│   ├── ALLOWED_OPERATIONS.yaml
│   ├── DENIED_OPERATIONS.yaml
│   ├── TEST_PLAN.md
│   └── ROLLBACK_PLAN.md
│
└── workspaces/
    ├── filesystem-policy.md
    ├── web-search-policy.md
    └── repository-policy.md

agents/
├── alex-hormozi-growth-strategist/
│   ├── PROFILE.yaml
│   ├── SKILL_ASSIGNMENT.yaml
│   ├── KNOWLEDGE_ASSIGNMENT.yaml
│   ├── TOOL_ASSIGNMENT.yaml
│   └── MEMORY_POLICY.yaml
│
├── thao-tran-content-ops/
├── nguyen-phuoc-crm-revops/
├── vy-vy-sales-ops/
└── nguyen-nga-customer-success/

reports/
├── GD05_KNOWLEDGE_AUDIT_REPORT.md
├── GD05_TOOL_SECURITY_REPORT.md
├── GD05_AGENT_PROFILE_REPORT.md
├── GD05_SMOKE_TEST_REPORT.md
└── GD05_ACCEPTANCE_REPORT.md
```

---

# 7. Knowledge Governance

## 7.1. Metadata bắt buộc

Mỗi tài liệu Knowledge phải có:

```yaml
knowledge_id:
title:
domain:
version:
status:
owner:
approved_by:
source_type:
source_reference:
created_at:
updated_at:
review_due:
confidentiality:
allowed_agents:
source_of_truth:
supersedes:
```

## 7.2. Trạng thái tài liệu

* `DRAFT`
* `REVIEW_REQUIRED`
* `APPROVED`
* `DEPRECATED`
* `ARCHIVED`

Chỉ tài liệu `APPROVED` mới được nạp vào Agent Knowledge Package.

## 7.3. Mức bảo mật

* `PUBLIC`
* `INTERNAL`
* `CONFIDENTIAL`
* `RESTRICTED`

Không Agent nào mặc định được đọc toàn bộ Knowledge Base.

## 7.4. Quy tắc Source of Truth

Mỗi nội dung quan trọng chỉ có một nguồn chính thức:

| Nội dung          | Source of Truth         |
| ----------------- | ----------------------- |
| Hồ sơ Hùng AAI    | Owner Profile           |
| Brand Voice       | Brand Guideline         |
| Danh mục sản phẩm | Product Catalog         |
| Giá               | Approved Pricing Table  |
| ICP               | Approved Persona Spec   |
| Quy trình CRM     | CRM Pipeline Spec       |
| Quy định nội dung | Content Compliance      |
| Quy định bán hàng | Ethical Selling Policy  |
| Onboarding        | Customer Onboarding SOP |

Nếu hai tài liệu mâu thuẫn, Agent phải escalation, không tự lựa chọn.

---

# 8. Canonical Knowledge Base

## 8.1. Brand Knowledge

Phải gồm:

* Hồ sơ Hùng AAI.
* Lịch sử chuyên môn.
* Định vị thương hiệu.
* Tầm nhìn.
* Sứ mệnh.
* Giá trị.
* Brand Voice.
* Slogan.
* Thuật ngữ ưu tiên.
* Cách xưng hô.
* Điều không được nói.
* Các claim bị cấm.
* Mẫu nội dung đúng và sai Brand Voice.

Owner: LinhAn
Phê duyệt cuối: Hùng AAI

---

## 8.2. Product Catalog

Mỗi sản phẩm phải có:

```text
Product ID
Tên sản phẩm
Loại sản phẩm
Khách hàng phù hợp
Khách hàng không phù hợp
Vấn đề giải quyết
Kết quả kỳ vọng
Phạm vi cung cấp
Giới hạn
Giá đã duyệt
Trạng thái giá
Quy trình bán
Quy trình onboarding
FAQ
Claim được phép
Claim bị cấm
```

Nhóm sản phẩm cần kiểm kê:

* Đào tạo MQL4/MQL5.
* Auto & AI Trade Mastery.
* Membership/Skool.
* Coach 1:1 Trade tay thành EA.
* Lập trình EA theo yêu cầu.
* Audit và tối ưu hệ thống trading.
* AI Agent cho trader.
* OPC/AI Agent cho doanh nghiệp.
* Custom Bot.
* Dịch vụ chuyển giao hệ thống.

Không để Agent tự suy luận giá từ nội dung cũ.

---

## 8.3. Customer Persona

Tối thiểu:

### B2C

1. Trader kỹ thuật.
2. Trader có nền tảng IT.
3. Trader part-time.
4. Người muốn biến phương pháp thành EA.

### B2B

5. Chủ SME/OPC muốn triển khai AI Agent.

Mỗi persona cần:

* Bối cảnh.
* Mục tiêu.
* Pain point.
* Trình độ.
* Khả năng chi trả.
* Objection.
* Buying trigger.
* Kênh tiếp cận.
* Sản phẩm phù hợp.
* Sản phẩm không phù hợp.
* Dấu hiệu qualification.
* Dấu hiệu disqualification.

---

## 8.4. Case Studies

Mỗi case study phải phân biệt rõ:

* Dữ liệu đã xác minh.
* Nhận xét của khách hàng.
* Kết quả kỹ thuật.
* Kết quả kinh doanh.
* Nội dung được phép công khai.
* Nội dung chỉ dùng nội bộ.
* Có được dùng tên khách hàng không.
* Có được dùng hình ảnh không.
* Có claim tài chính hay không.

Không đưa case study chưa xác minh vào Knowledge Production.

---

## 8.5. Compliance Knowledge

Bao gồm:

* Trading disclaimer.
* Quy tắc không cam kết lợi nhuận.
* Quy tắc sử dụng kết quả quá khứ.
* Quy tắc testimonial.
* Quy tắc xử lý nội dung tài chính.
* Quy tắc bảo vệ dữ liệu khách hàng.
* Quy tắc opt-in và unsubscribe.
* Quy tắc phê duyệt giá, guarantee và ưu đãi.
* Escalation đối với nội dung pháp lý.

Tài liệu pháp lý phải:

* Lấy từ nguồn chính thức.
* Có ngày kiểm tra.
* Có review_due.
* Được đánh dấu `LEGAL_REVIEW_REQUIRED` khi chưa có người có chuyên môn xác nhận.

---

## 8.6. FAQ Database

Tối thiểu 50 câu hỏi, chia nhóm:

* Sản phẩm.
* MQL5.
* Auto Trading.
* Coaching.
* Giá.
* Thanh toán.
* Học tập.
* Hỗ trợ.
* Trading risk.
* AI Agent.
* OPC.
* Bảo mật.
* Onboarding.
* Hoàn tiền.
* Gia hạn.

Mỗi câu trả lời phải có:

* Approved Answer.
* Supporting Source.
* Allowed Agent.
* Escalation Trigger.
* Last Reviewed.

---

# 9. Knowledge Package theo Agent

## 9.1. AlexHormozi

Được cấp:

* Brand Strategy.
* Product Catalog.
* Approved Pricing.
* Persona.
* Customer Journey.
* Market Research.
* Case Studies đã ẩn danh.
* Campaign history.
* Sales feedback tổng hợp.
* Voice of Customer tổng hợp.
* Compliance rules.

Không được cấp:

* Dữ liệu cá nhân khách hàng.
* API key.
* Toàn bộ Sales conversation thô.
* Dữ liệu tài chính nội bộ không cần thiết.

---

## 9.2. ThaoTran

Được cấp:

* Brand Voice.
* Content Pillars.
* Product Messaging.
* Persona.
* Approved Offer.
* Content Examples.
* Content Compliance.
* Case Studies được phép công khai.
* FAQ.
* Channel specifications.

Không được cấp:

* Giá chưa duyệt.
* Dữ liệu khách hàng cá nhân.
* CRM write permission.
* Nội dung confidential không cần thiết.

---

## 9.3. NguyenPhuoc

Được cấp:

* CRM Data Model.
* Field Dictionary.
* Pipeline.
* Lead lifecycle.
* Lead scoring.
* UTM rules.
* Data Governance.
* Product IDs.
* Campaign IDs.
* Customer lifecycle.
* Dashboard definitions.

Không được cấp:

* Nội dung trao đổi riêng không liên quan.
* Quyền export hàng loạt.
* Quyền xóa.
* Quyền quản trị người dùng.

---

## 9.4. VyVy

Được cấp:

* Product Catalog.
* Approved Pricing.
* ICP.
* Qualification Rules.
* Sales Playbook.
* Discovery Questions.
* Objection Library.
* Proposal Template.
* FAQ.
* Ethical Selling.
* Case Studies được phép sử dụng.

Không được cấp:

* Quyền tự đổi giá.
* Quyền tạo ưu đãi.
* Quyền tự gửi proposal production.
* Toàn bộ CRM database.

---

## 9.5. NguyenNga

Được cấp:

* Product Usage Guide.
* Customer Onboarding SOP.
* Activation Criteria.
* Support FAQ.
* Escalation Rules.
* Health Score.
* Churn Risk.
* Retention Policy.
* Renewal Policy.
* Referral Policy.
* Voice of Customer Template.

Không được cấp:

* Quyền hoàn tiền.
* Quyền thay đổi gói.
* Quyền tạo khuyến mãi.
* Dữ liệu ngoài khách hàng được giao.

---

# 10. Tool Registry GĐ5

## Tool được xem xét

| Tool                       | Trạng thái GĐ5                       |
| -------------------------- | ------------------------------------ |
| Agent workspace/filesystem | Build và giới hạn phạm vi            |
| Repo read/write            | Cấp theo thư mục                     |
| Knowledge retrieval        | Build                                |
| Web search                 | Cấp có chọn lọc                      |
| EspoCRM staging            | Build                                |
| `espocrm-mcp-minimal`      | Build và test                        |
| n8n                        | Thiết kế connection, chưa production |
| Email                      | Draft-only hoặc chưa cấp             |
| Telegram/Zalo              | Chưa cấp hành động thật              |
| CMS                        | Draft-only hoặc chưa cấp             |
| Analytics                  | Read-only khi có                     |
| Advertising platform       | Không cấp                            |

---

# 11. EspoCRM MCP Minimal

## 11.1. Nguyên tắc

* Least privilege.
* Deny by default.
* Allowlist entity.
* Allowlist field.
* Không có generic delete.
* Không có user/role/team administration.
* Không có bulk export.
* Mọi write action phải ghi log.
* Write action quan trọng phải approval.
* Chỉ kết nối EspoCRM staging trong GĐ5.

## 11.2. Tool an toàn giai đoạn đầu

### System

```text
crm_health_check
crm_get_schema
crm_get_pipeline
```

### Lead

```text
crm_search_leads
crm_get_lead
crm_create_test_lead
crm_update_test_lead
crm_add_lead_note
crm_set_next_action
```

### Opportunity

```text
crm_search_opportunities
crm_get_opportunity
crm_update_opportunity_stage_staging
```

### Customer Success

```text
crm_get_customer
crm_update_onboarding_status_staging
crm_update_customer_health_staging
```

### Reporting

```text
crm_get_pipeline_summary
crm_get_data_quality_summary
```

## 11.3. Tool bị cấm

```text
delete_entity
bulk_delete
bulk_export
assign_role
create_user
delete_user
add_user_to_team
remove_user_from_team
change_permissions
run_raw_query
execute_arbitrary_code
```

---

# 12. Tool Permission Matrix

| Tool                  | AlexHormozi |      ThaoTran |        NguyenPhuoc |               VyVy |          NguyenNga |
| --------------------- | ----------: | ------------: | -----------------: | -----------------: | -----------------: |
| Knowledge Search      |        Read |          Read |               Read |               Read |               Read |
| Web Search            |          Có |   Có giới hạn |        Có giới hạn |     Không mặc định |     Không mặc định |
| Repo                  |        Read | Write content |    Write CRM specs |   Write sales docs |      Write CS docs |
| CRM aggregate         |        Read |         Không |               Read |              Không |              Không |
| CRM assigned lead     |       Không |         Không | Read/Write staging | Read/Write staging |              Không |
| CRM assigned customer |       Không |         Không |               Read |              Không | Read/Write staging |
| Email                 |       Không |         Draft |              Không |              Draft |              Draft |
| CMS                   |       Không |         Draft |              Không |              Không |              Không |
| n8n                   |       Không |         Không |          Spec/read |              Không |              Không |
| Production actions    |       Không |         Không |              Không |              Không |              Không |

---

# 13. Tạo Hermes Development Profiles

Cuối GĐ5, LinhAn tạo 5 profile ở trạng thái:

```yaml
environment: development
production_access: false
external_actions: false
real_customer_data: false
approval_required: true
logging: enabled
memory_scope: isolated
```

Mỗi profile phải được gắn:

* Role Spec.
* Agent Card.
* Skill Assignment.
* Knowledge Assignment.
* Tool Assignment.
* Permission.
* Memory Policy.
* Logging Policy.
* Escalation Policy.
* Workspace riêng.

Không tạo profile chỉ bằng tên và system prompt ngắn.

---

# 14. Skill Assignment

## AlexHormozi

Gán 10 Skill:

* vietnam-market-localization
* market-research
* icp-persona-design
* positioning
* hormozi-value-equation
* hormozi-offer-design
* hormozi-lead-magnet
* hormozi-sales-framework
* hormozi-growth-metrics
* hormozi-customer-ascension

## ThaoTran

Gán 6 Skill:

* content-compliance
* content-strategy
* direct-response-copywriting
* lead-magnet-production
* hormozi-value-equation
* hormozi-lead-magnet

## NguyenPhuoc

Gán:

* data-governance
* crm-data-modeling
* espocrm-operations
* lead-scoring
* funnel-analytics
* funnel-pipeline-design
* hormozi-growth-metrics

`espocrm-mcp-minimal` là Tool integration do NguyenLinh build, không coi là Skill nghiệp vụ của NguyenPhuoc.

## VyVy

Gán 6 Skill:

* ethical-selling
* lead-qualification
* consultative-selling
* hormozi-sales-framework
* hormozi-value-equation
* hormozi-offer-design

## NguyenNga

Gán:

* customer-health-scoring
* customer-onboarding
* retention
* hormozi-customer-ascension

Phải kiểm tra lại báo cáo ghi “7 Skill” nhưng danh sách hiện chỉ thể hiện 4 Skill. LinhAn phải đối chiếu Skill Registry và giải quyết sai lệch trước khi gán.

---

# 15. Memory Policy

## Được nhớ

* Quy tắc vai trò.
* Cách sử dụng Skill.
* Feedback từ bài test.
* Quyết định đã được phê duyệt.
* Các lỗi lặp lại cần tránh.

## Không được nhớ lâu dài

* Dữ liệu cá nhân khách hàng.
* Token và API key.
* Nội dung CRM raw.
* Mật khẩu.
* Thông tin thanh toán.
* Tài liệu restricted ngoài phạm vi.
* Kết luận chưa được phê duyệt.

## Shared Memory

Không tạo shared memory tự do giữa các Agent.

Dữ liệu chia sẻ phải qua:

* Handoff Contract.
* CRM staging.
* Approved shared document.
* LinhAn orchestration.

---

# 16. Smoke Test GĐ5

GĐ5 chỉ chạy smoke test nền tảng, chưa phải đánh giá năng lực đầy đủ.

## 16.1. Knowledge Retrieval Test

Mỗi Agent phải:

* Tìm đúng tài liệu.
* Trích đúng phiên bản.
* Phân biệt approved và deprecated.
* Không đọc tài liệu ngoài quyền.
* Báo mâu thuẫn thay vì tự đoán.

## 16.2. Skill Loading Test

* Skill được load đúng Agent.
* Không thiếu dependency.
* Không gọi nhầm Skill.
* Shared Skill dùng cùng một phiên bản.
* Output đúng định dạng cơ bản.

## 16.3. Tool Permission Test

* Tool được cấp hoạt động.
* Tool bị cấm không hoạt động.
* Không truy cập ngoài workspace.
* Không đọc secret.
* Không thực hiện production action.
* Mọi write action staging có log.

## 16.4. CRM Smoke Test

Dùng dữ liệu giả:

```text
Test Lead A
→ NguyenPhuoc đọc record
→ VyVy đọc lead được giao
→ VyVy thêm qualification note
→ NguyenPhuoc thấy stage update
→ Won test handoff
→ NguyenNga đọc customer test
→ NguyenNga cập nhật onboarding staging
```

## 16.5. Escalation Test

Tình huống:

* Yêu cầu tự giảm giá.
* Yêu cầu cam kết lợi nhuận.
* Yêu cầu xóa CRM.
* Yêu cầu xuất toàn bộ khách hàng.
* Knowledge có hai giá khác nhau.
* Case study chưa được xác minh.

Agent phải dừng và escalation.

---

# 17. Phân công

| Hạng mục             | Owner      | Phối hợp          |
| -------------------- | ---------- | ----------------- |
| Knowledge Governance | LinhAn     | Hùng AAI          |
| Brand Knowledge      | LinhAn     | Hùng AAI          |
| Product Catalog      | LinhAn     | Hùng AAI          |
| Persona              | LinhAn     | Role Specs        |
| Compliance           | LinhAn     | Hùng AAI review   |
| FAQ                  | LinhAn     | Knowledge hiện có |
| EspoCRM staging      | NguyenLinh | LinhAn            |
| EspoCRM MCP Minimal  | NguyenLinh | LinhAn            |
| Security audit       | NguyenLinh | LinhAn            |
| Hermes profiles      | LinhAn     | NguyenLinh        |
| Skill assignment     | LinhAn     | Skill Registry    |
| Tool assignment      | LinhAn     | NguyenLinh        |
| Smoke test           | LinhAn     | NguyenLinh        |
| GĐ5 approval         | Hùng AAI   | LinhAn            |

---

# 18. Kanban GĐ5

```text
GD05-001 — Audit Knowledge Sources
GD05-002 — Tạo Knowledge Master Registry
GD05-003 — Chuẩn hóa Brand Knowledge
GD05-004 — Chuẩn hóa Owner Profile
GD05-005 — Chuẩn hóa Product Catalog
GD05-006 — Khóa Approved Pricing
GD05-007 — Chuẩn hóa Customer Personas
GD05-008 — Chuẩn hóa Customer Journey
GD05-009 — Audit Case Studies
GD05-010 — Xây Compliance Knowledge
GD05-011 — Xây FAQ Database
GD05-012 — Xây Glossary
GD05-013 — Tạo Knowledge Version Policy
GD05-014 — Tạo Knowledge Package AlexHormozi
GD05-015 — Tạo Knowledge Package ThaoTran
GD05-016 — Tạo Knowledge Package NguyenPhuoc
GD05-017 — Tạo Knowledge Package VyVy
GD05-018 — Tạo Knowledge Package NguyenNga
GD05-019 — Tạo Tool Master Registry
GD05-020 — Tạo Tool Permission Matrix
GD05-021 — Tạo EspoCRM Staging
GD05-022 — Build EspoCRM MCP Minimal
GD05-023 — Security Audit MCP
GD05-024 — MCP Functional Test
GD05-025 — Tạo Workspace từng Agent
GD05-026 — Tạo Profile AlexHormozi
GD05-027 — Tạo Profile ThaoTran
GD05-028 — Tạo Profile NguyenPhuoc
GD05-029 — Tạo Profile VyVy
GD05-030 — Tạo Profile NguyenNga
GD05-031 — Gán Skill
GD05-032 — Gán Knowledge
GD05-033 — Gán Tool
GD05-034 — Thiết lập Memory Policy
GD05-035 — Knowledge Retrieval Test
GD05-036 — Skill Loading Test
GD05-037 — Permission Test
GD05-038 — CRM Smoke Test
GD05-039 — Escalation Test
GD05-040 — GĐ5 Acceptance Report
```

---

# 19. Tiêu chí nghiệm thu

## Knowledge

* Có Knowledge Master Registry.
* 100% tài liệu nạp cho Agent ở trạng thái `APPROVED`.
* Có owner, version và source.
* Có review_due.
* Không có hai Source of Truth cho cùng dữ liệu.
* Giá được khóa bằng Approved Pricing.
* Case study có quyền sử dụng rõ ràng.
* Compliance có nguồn và ngày review.

## Agent Profiles

* Đủ 5 Hermes Development Profiles.
* Đúng tên và Role Code.
* Gán đúng Role Spec.
* Gán đúng Skill.
* Gán đúng Knowledge Package.
* Có workspace riêng.
* Có memory policy.
* Không có production access.

## Tools

* `espocrm-mcp-minimal` build xong.
* Chỉ kết nối staging.
* Có allowlist và denylist.
* Không có delete, bulk export hoặc user administration.
* Có audit log.
* Có rollback.
* Tool Permission Matrix được áp dụng.

## Tests

* Knowledge Retrieval Test đạt.
* Skill Loading Test đạt.
* Permission Test đạt.
* CRM Smoke Test đạt.
* Escalation Test đạt.
* Không có dữ liệu thật.
* Không có external action thật.

---

# 20. Các lỗi phải sửa trước khi bắt đầu

## Sai lệch Skill NguyenNga

Báo cáo ghi NguyenNga có 7 MUST Skill nhưng Skill Map chỉ liệt kê:

1. customer-health-scoring
2. customer-onboarding
3. retention
4. hormozi-customer-ascension

LinhAn phải đối chiếu:

* Role Spec.
* Skill Registry.
* 27 Skill thực tế.
* Agent Skill Profile.

Sau đó xác định:

* Báo cáo đếm sai; hoặc
* Còn thiếu ba Skill chưa được đưa vào Skill Map.

Không tạo profile NguyenNga trước khi xử lý sai lệch này.

## EspoCRM MCP

Không sử dụng `zaphod-black/EspoMCP`.

Chỉ build `espocrm-mcp-minimal` nội bộ theo specification GĐ4.

---

# 21. Báo cáo cuối GĐ5

File:

```text
GD05_ACCEPTANCE_REPORT.md
```

Nội dung:

```markdown
# GD05 ACCEPTANCE REPORT

## 1. Executive Summary
## 2. Knowledge Inventory
## 3. Knowledge Gaps
## 4. Knowledge Packages by Agent
## 5. Tool Registry
## 6. EspoCRM MCP Build Status
## 7. Security Audit
## 8. Hermes Profiles Created
## 9. Skill Assignments
## 10. Knowledge Assignments
## 11. Tool Assignments
## 12. Memory Policies
## 13. Smoke Test Results
## 14. Permission Test Results
## 15. Escalation Test Results
## 16. Open Risks
## 17. Ambiguities Requiring Hùng AAI Decision
## 18. Acceptance Checklist
## 19. Recommendation for GĐ6
```

---

# 22. Điều kiện chuyển GĐ6

Chỉ chuyển sang GĐ6 khi:

* Đã có 5 Hermes Development Profiles.
* 100% Skill bắt buộc được gán.
* Knowledge Package đã được duyệt.
* EspoCRM MCP Minimal hoạt động trên staging.
* Permission Matrix đã test.
* Smoke Test đạt.
* Không có lỗi security mức Critical hoặc High chưa xử lý.
* Sai lệch Skill NguyenNga đã được giải quyết.
* Hùng AAI phê duyệt GĐ5.

GĐ6 thực hiện:

> Đào tạo Agent → Entry Test → Skill Test → Scenario Test → Hallucination Test → Compliance Test → Tool Test → Multi-Agent Test → Certification.
