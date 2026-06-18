---
name: espocrm-operations
description: "Vận hành EspoCRM cho phòng Marketing-Sales OPC: quản lý pipeline, workflow automation, báo cáo, và bảo trì hệ thống — dựa trên EspoCRM REST API"
version: 1.0.0-dev
agent: NguyenPhuoc
category: Operations/CRM
tools:
  - espocrm
inputs:
  - crm_schema
  - pipeline_config
  - automation_rules
outputs:
  - workflow_config
  - dashboard_report
  - health_check
---

# EspoCRM Operations — Vận Hành CRM Cho Phòng Marketing-Sales

## Tổng Quan

Skill `espocrm-operations` là trung tâm vận hành **EspoCRM** cho phòng Marketing-Sales OPC của Hùng AAI. NguyenPhuoc chịu trách nhiệm toàn bộ hệ thống: từ cấu hình pipeline, thiết lập workflow automation, tạo báo cáo dashboard, đến bảo trì và data hygiene định kỳ.

EspoCRM là open-source CRM mã nguồn mở, kiến trúc entity-based, cung cấp **125+ REST API endpoints**, hỗ trợ webhook, workflow engine (BPMN), và khả năng mở rộng qua custom entity. Mọi thao tác với EspoCRM trong hệ thống Hùng AAI — từ tạo lead, chuyển stage, gửi email tự động, đến xuất báo cáo — đều thực hiện qua REST API.

Skill này là **đầu mối duy nhất** cho mọi interaction với EspoCRM. Các skill khác (funnel-pipeline-design, data-governance, content-strategy...) không gọi API CRM trực tiếp — chúng gửi input cho skill này, và skill này thực thi.

---

## Phần 1: Kiến Trúc EspoCRM & API Cơ Bản

### 1.1 Tổng Quan Hệ Thống

```
┌──────────────────────────────────────────────────────────┐
│                    EspoCRM Instance                       │
│                                                          │
│  ┌─────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐ │
│  │  Leads  │  │ Contacts │  │Opportunity│  │  Tasks   │ │
│  └────┬────┘  └────┬─────┘  └────┬─────┘  └────┬─────┘ │
│       │            │             │              │        │
│  ┌────┴────────────┴─────────────┴──────────────┴────┐  │
│  │              REST API (125+ endpoints)             │  │
│  └────────────────────────┬──────────────────────────┘  │
│                           │                              │
│  ┌────────────────────────┴──────────────────────────┐  │
│  │  Workflow Engine — BPMN Automation — Webhooks     │  │
│  └───────────────────────────────────────────────────┘  │
└──────────────────────────────────────────────────────────┘
```

### 1.2 API Authentication

EspoCRM REST API dùng **API Key** hoặc **HMAC** authentication. Với Hùng AAI, toàn bộ agent dùng API Key của user `nguyenphuoc-admin`.

```bash
# Base URL
BASE_URL="https://crm.hungaai.vn/api/v1"

# Header chuẩn cho mọi request
X-Api-Key: ${ESPOCRM_API_KEY}
Content-Type: application/json
```

**Nguyên tắc bảo mật:**
- API Key lưu trong environment variable, KHÔNG hardcode trong code
- API Key có scope giới hạn (CRUD entity cần thiết, không full admin)
- Audit log MỌI lần dùng API với entity PII
- Token rotation mỗi 90 ngày

### 1.3 CRUD Entities Cơ Bản

EspoCRM tổ chức dữ liệu theo **entity** — mỗi entity là một loại đối tượng (Lead, Contact, Account, Opportunity, Task...).

| Thao tác | HTTP Method | Endpoint | Mô tả |
|----------|-------------|----------|-------|
| **List** | GET | `/Lead` | Lấy danh sách lead (có filter, sort, pagination) |
| **Read** | GET | `/Lead/{id}` | Đọc chi tiết 1 lead |
| **Create** | POST | `/Lead` | Tạo lead mới |
| **Update** | PATCH | `/Lead/{id}` | Cập nhật 1 phần lead |
| **Delete** | DELETE | `/Lead/{id}` | Xóa lead (soft-delete mặc định) |
| **Mass Update** | PUT | `/Lead` | Cập nhật hàng loạt |
| **Count** | GET | `/Lead?select=id&maxSize=0&countTotal=true` | Đếm tổng số |

**Ví dụ tạo lead mới từ FB Ads:**

```json
POST /api/v1/Lead
{
  "firstName": "Nguyễn Văn",
  "lastName": "Tuấn",
  "emailAddress": "tuan.nguyen@gmail.com",
  "phoneNumber": "0903123456",
  "source": "Facebook Ads",
  "description": "Đăng ký checklist EA từ FB Lead Ads",
  "leadScore": 0
}
```

### 1.4 Search & Filter

EspoCRM hỗ trợ bộ filter mạnh qua query parameters:

| Parameter | Mô tả | Ví dụ |
|-----------|-------|-------|
| `where` | Điều kiện lọc JSON | `[{"type":"equals","attribute":"stage","value":"Lead Mới"}]` |
| `select` | Chọn trường trả về | `firstName,lastName,emailAddress` |
| `orderBy` | Sắp xếp | `createdAt` |
| `order` | Hướng sắp xếp | `desc` / `asc` |
| `maxSize` | Số records tối đa | `50` |
| `offset` | Phân trang | `0` |
| `q` | Full-text search | `Nguyễn` |

**Ví dụ: Tìm tất cả lead hot chưa được assign:**

```
GET /Lead?where[0][type]=equals&where[0][attribute]=leadScore&where[0][value]=51
&where[1][type]=greaterThan&where[1][attribute]=leadScore&where[1][value]=80
&where[2][type]=isNull&where[2][attribute]=assignedUserId
&orderBy=createdAt&order=desc&maxSize=20
```

### 1.5 Relationship API

EspoCRM entities liên kết qua relationship. API hỗ trợ link/unlink:

| Thao tác | Endpoint | Mô tả |
|----------|----------|-------|
| **Link** | POST `/Lead/{id}/link` | Liên kết 2 entity |
| **Unlink** | DELETE `/Lead/{id}/link` | Gỡ liên kết |
| **Get Related** | GET `/Lead/{id}/opportunities` | Lấy entity liên quan |

**Ví dụ: Link lead với contact sau khi qualified:**

```json
POST /api/v1/Lead/lead_12345/link
{
  "entityType": "Contact",
  "id": "contact_67890",
  "link": "contacts"
}
```

---

## Phần 2: Pipeline Management

### 2.1 Pipeline Stages

Pipeline CRM ánh xạ với 7 stage (đã định nghĩa trong `funnel-pipeline-design`):

| # | Stage CRM | Mục Đích | Entity Loại |
|---|-----------|----------|-------------|
| 1 | **Lead Mới** | Lead mới vào hệ thống, chưa có tương tác | Lead |
| 2 | **Đã Liên Hệ** | Đã tương tác lần đầu (mở email, click link) | Lead |
| 3 | **Đang Tư Vấn** | Đang trao đổi, tham gia webinar, chat Zalo | Lead/Opportunity |
| 4 | **Gửi Proposal** | Đã gửi báo giá/link thanh toán | Opportunity |
| 5 | **Chốt (Won)** | Thanh toán thành công | Opportunity |
| 5b | **Chốt (Lost)** | Từ chối/hết hạn | Opportunity |
| 6 | **Onboarding** | Khách mới đang kích hoạt sản phẩm | Contact |
| 7 | **Active Customer** | Khách hàng active, sẵn sàng upsell | Contact |

### 2.2 Quản Lý Pipeline Stages

**Tạo stage mới:**

```json
POST /api/v1/OpportunityStage
{
  "name": "Đang Tư Vấn",
  "probability": 50,
  "sortOrder": 3,
  "stageType": "In Process"
}
```

**Cập nhật probability theo stage:**

| Stage | Probability | Giải thích |
|-------|-------------|------------|
| Lead Mới | 5% | Chưa có tương tác |
| Đã Liên Hệ | 15% | Đã có engagement |
| Đang Tư Vấn | 40% | Đang trao đổi sâu |
| Gửi Proposal | 70% | Đã gửi báo giá |
| Chốt (Won) | 100% | Đã thanh toán |
| Chốt (Lost) | 0% | Từ chối |

### 2.3 Move Opportunity Qua Stage

**Cập nhật stage của opportunity:**

```json
PATCH /api/v1/Opportunity/opp_12345
{
  "stage": "Gửi Proposal",
  "probability": 70,
  "lastStageChange": "2026-06-18T14:30:00+07:00"
}
```

**Quy tắc chuyển stage:**
- Không được skip stage (Lead Mới → Gửi Proposal là không hợp lệ)
- Mỗi lần chuyển stage phải ghi log: ai chuyển, lý do, timestamp
- Stage "Chốt (Lost)" phải có `lostReason` bắt buộc
- Chuyển sang Won → tự động kích hoạt onboarding sequence (xem Phần 3)

### 2.4 API Lấy Pipeline Value

```bash
# Tổng giá trị pipeline theo stage
GET /Opportunity?select=stage,amount&where[0][type]=notEquals&where[0][attribute]=stage&where[0][value]=Chốt (Won)
```

Tính toán pipeline value = SUM(amount) của từng stage, nhân với probability tương ứng để có weighted pipeline value.

---

## Phần 3: Workflow Automation

Workflow automation là TRÁI TIM của EspoCRM Operations. Mọi trigger phải được cấu hình chính xác — sai 1 trigger có thể làm rơi lead, mất doanh thu.

### 3.1 Workflow: Lead Mới → Auto Assign + Welcome Email

**Trigger:** Lead được tạo mới (entity `Lead`, event `afterCreate`).

**Điều kiện:**
- `source` KHÔNG rỗng
- `assignedUserId` chưa được set (lead mới từ form/ads)

**Hành động tự động:**
1. **Assign cho VyVy** — set `assignedUserId` = ID của VyVy trong CRM
2. **Gửi email welcome** — nếu lead có `emailAddress`, gửi template `welcome-lead`:
   - Subject: "Chào mừng đến với Hùng AAI, [firstName]!"
   - Nội dung: giới thiệu ngắn + link lead magnet (checklist/eBook)
3. **Tag nguồn lead** — set `leadSource` = giá trị từ UTM hoặc form
4. **Lead score = 0** — khởi tạo điểm
5. **Tạo note** — "Lead được tạo tự động từ [source] lúc [timestamp]"

**Cấu hình API workflow (EspoCRM Formula Sandbox):**

```javascript
// Workflow: Lead Mới → Assign + Welcome Email
ifThen(
  entity\isNew() && entity\get('assignedUserId') == null,
  entity\set('assignedUserId', 'vyvy_user_id'),
  entity\set('leadScore', 0),
  entity\set('nextAction', 'Gửi email welcome')
);
```

### 3.2 Workflow: Lead Qualified → Tạo Contact + Opportunity + Notify

**Trigger:** Lead chuyển stage từ "Đã Liên Hệ" sang "Đang Tư Vấn".

**Điều kiện:** `leadScore` ≥ 30 (đã có engagement đáng kể).

**Hành động tự động:**
1. **Tạo Contact** từ dữ liệu Lead:
   - Copy: firstName, lastName, email, phone, source
   - Set: `contactType` = "Prospect"
2. **Tạo Opportunity** linked với Contact:
   - Set: `stage` = "Đang Tư Vấn", `probability` = 40%
   - `amount` = theo `productInterest` (nếu MQL5 Course = 5M, OPC Challenge = 10M, Custom Bot = 30M)
3. **Notify VyVy** qua EspoCRM notification:
   - "Lead [Tên] vừa qualified → Opportunity đã được tạo. Gọi tư vấn trong 24h."
4. **Tạo Task** "Gọi tư vấn" assigned cho VyVy, due date = now + 24h

**Cấu hình API:**

```json
POST /api/v1/Contact
{
  "firstName": "lead_firstName",
  "lastName": "lead_lastName",
  "emailAddress": "lead_email",
  "phoneNumber": "lead_phone",
  "source": "lead_source"
}
// Sau đó:
POST /api/v1/Opportunity
{
  "name": "Cơ hội — [lead_fullName]",
  "stage": "Đang Tư Vấn",
  "amount": "5000000",
  "probability": 40,
  "contactId": "contact_id_vừa_tạo",
  "assignedUserId": "vyvy_user_id"
}
```

### 3.3 Workflow: Opportunity Stage Change → Log Activity + Update Probability

**Trigger:** Opportunity thay đổi `stage`.

**Hành động tự động:**
1. **Log activity** — tạo entity `Activities` ghi: stage cũ → stage mới, timestamp, agent
2. **Cập nhật probability** — tự động set probability theo bảng (xem 2.2)
3. **Cập nhật `lastStageChange`** = now
4. **Tạo note trên opportunity** — "Stage changed to [stage mới] by [agent] at [timestamp]"

**Probability auto-update formula:**

```javascript
// EspoCRM Formula Sandbox
$probability = switch(
  stage,
  'Lead Mới', 5,
  'Đã Liên Hệ', 15,
  'Đang Tư Vấn', 40,
  'Gửi Proposal', 70,
  'Chốt (Won)', 100,
  'Chốt (Lost)', 0,
  10 // default
);
entity\set('probability', $probability);
```

### 3.4 Workflow: Deal Won → Tạo Onboarding Task Cho NguyenNga

**Trigger:** Opportunity `stage` = "Chốt (Won)".

**Điều kiện:** `amount` > 0 (đã có giá trị đơn hàng).

**Hành động tự động:**
1. **Chuyển Contact sang stage "Onboarding"** (entity Contact)
2. **Tạo Task "Onboarding khách mới"** assigned cho **NguyenNga**:
   - Name: "Onboarding — [contact_fullName] — [product]"
   - Due date: now + 7 days (deadline hoàn thành onboarding)
   - Description: checklist onboarding từng bước
3. **Gửi email cảm ơn + invoice** đến contact email
4. **Kích hoạt onboarding email sequence** (7 ngày — gửi qua email marketing platform)
5. **Tag `ready_for_upsell` schedule** — set reminder 30 ngày sau
6. **Gửi notification cho NguyenNga** qua EspoCRM:
   - "Khách [Tên] vừa mua [Sản phẩm]. Onboarding cần hoàn thành trước [date]."

**Cấu hình API tạo task onboarding:**

```json
POST /api/v1/Task
{
  "name": "Onboarding — Nguyễn Văn Tuấn — MQL5 Course",
  "assignedUserId": "nguyennga_user_id",
  "dateEnd": "2026-06-25",
  "status": "Pending",
  "priority": "High",
  "description": "1. Gửi email welcome\n2. Hỗ trợ cài EA\n3. Check-in ngày 3\n4. Check-in ngày 7\n5. Xác nhận hoàn thành"
}
```

### 3.5 Bảng Tổng Workflow Automation

| Workflow | Trigger | Điều Kiện | Hành Động | Agent Liên Quan |
|----------|---------|-----------|-----------|-----------------|
| **Lead Welcome** | Lead created | Có email, chưa assign | Assign VyVy, gửi email, tag source | VyVy |
| **Lead Qualified** | Stage → "Đang Tư Vấn" | Score ≥ 30 | Tạo Contact + Opportunity, notify VyVy | VyVy |
| **Stage Change Log** | Opportunity stage change | Luôn luôn | Log activity, update probability | Auto |
| **Deal Won** | Stage → "Chốt (Won)" | Amount > 0 | Tạo onboarding task, gửi invoice, sequence email | NguyenNga |
| **Lead Cold** | Không tương tác 30 ngày | Score giảm về <20 | Chuyển vào re-engagement | Auto |
| **Deal Lost** | Stage → "Chốt (Lost)" | lostReason có | Tag lý do, nurture sequence | VyVy |

---

## Phần 4: Báo Cáo & Dashboard

### 4.1 Pipeline Report

Báo cáo pipeline hàng tuần/tháng — đo lường sức khỏe pipeline sales.

**Pipeline Report — Số Lead/Stage:**

```
GET /Lead?select=stage&groupBy=stage
GET /Opportunity?select=stage,amount&groupBy=stage
```

| Stage | Số Lead/Opp | Tổng Giá Trị | Weighted Value | Conversion Rate |
|-------|-------------|-------------|----------------|-----------------|
| Lead Mới | 150 | — | — | — |
| Đã Liên Hệ | 60 | — | — | 40% |
| Đang Tư Vấn | 30 | 150M VNĐ | 60M VNĐ | 50% |
| Gửi Proposal | 15 | 120M VNĐ | 84M VNĐ | 50% |
| Chốt (Won) | 8 | 48M VNĐ | 48M VNĐ | 53% |

**Công thức weighted pipeline value:**
```
Weighted Value = Total Amount × (Probability / 100)
Pipeline Health Score = SUM(Weighted Value) / Monthly Target × 100
```

### 4.2 Agent Performance — VyVy

Báo cáo hiệu suất của VyVy (Sales Representative):

| Metric | Công Thức | Target |
|--------|-----------|--------|
| **Leads Assigned** | COUNT(lead assigned = VyVy) | 100-200/tháng |
| **Contact Rate** | Lead Đã Liên Hệ / Leads Assigned | ≥ 50% |
| **Qualify Rate** | Lead → Opportunity / Leads Assigned | ≥ 20% |
| **Win Rate** | Won / Total Opportunities | ≥ 30% |
| **Avg Sales Cycle** | AVG(Won.createdAt - Lead.createdAt) | ≤ 14 ngày |
| **Revenue Generated** | SUM(Won.amount) | Theo target tháng |

**API lấy dữ liệu performance VyVy:**

```bash
# Số lead assigned
GET /Lead?where[0][type]=equals&where[0][attribute]=assignedUserId&where[0][value]=vyvy_id&maxSize=0&countTotal=true

# Win rate
GET /Opportunity?where[0][type]=equals&where[0][attribute]=assignedUserId&where[0][value]=vyvy_id
&where[1][type]=equals&where[1][attribute]=stage&where[1][value]=Chốt (Won)
```

### 4.3 Campaign ROI Report

Báo cáo ROI theo từng chiến dịch (Facebook Ads, TikTok, Zalo, Organic, Referral):

| Metric | Công Thức |
|--------|-----------|
| **Spend** | Tổng chi phí campaign |
| **Leads Generated** | COUNT(lead WHERE source = campaign) |
| **CPL** | Spend / Leads Generated |
| **Customers** | COUNT(opportunity WHERE stage = Won AND source = campaign) |
| **CPA** | Spend / Customers |
| **Revenue** | SUM(amount WHERE stage = Won AND source = campaign) |
| **ROI** | (Revenue - Spend) / Spend × 100% |
| **ROAS** | Revenue / Spend |

### 4.4 Dashboard Output Format

`dashboard_report` output là JSON với cấu trúc:

```json
{
  "reportDate": "2026-06-18",
  "period": "weekly",
  "pipeline": {
    "totalLeads": 150,
    "totalOpportunities": 30,
    "totalPipelineValue": 150000000,
    "weightedPipelineValue": 60000000,
    "stages": [...]
  },
  "agentPerformance": {
    "vyvy": {
      "leadsAssigned": 120,
      "contactRate": 52,
      "winRate": 33,
      "revenueGenerated": 48000000
    }
  },
  "campaignROI": [
    {
      "source": "Facebook Ads",
      "spend": 5000000,
      "leads": 80,
      "cpl": 62500,
      "customers": 5,
      "cpa": 1000000,
      "revenue": 25000000,
      "roi": 400
    }
  ]
}
```

---

## Phần 5: Data Import & Export

### 5.1 Import CSV Lead Từ FB Ads, Zalo

**Quy trình import:**
1. Chuẩn hóa CSV columns map với EspoCRM fields (xem bảng mapping)
2. Validate dữ liệu: SĐT hợp lệ, email không rỗng, source hợp lệ
3. Import qua EspoCRM API với `skipDuplicateCheck=false`

**CSV Field Mapping:**

| CSV Column (FB Ads) | EspoCRM Field | Ghi Chú |
|---------------------|---------------|---------|
| `full_name` | `firstName` + `lastName` | Tách họ/tên |
| `email` | `emailAddress` | Lowercase, trim |
| `phone_number` | `phoneNumber` | Chuẩn `0xxxxxxxxx` |
| `campaign_name` | `source` | VD: "FB_Ads_Checklist_EA_2026" |
| `ad_name` | `description` | Tên ad cụ thể |
| `platform` | `leadSource` | "Facebook" / "Zalo" |
| `form_name` | `leadMagnet` | Tên lead magnet khách đăng ký |

**API import hàng loạt:**

```json
POST /api/v1/Lead/action/massCreate
{
  "data": [
    {
      "firstName": "Tuấn",
      "lastName": "Nguyễn Văn",
      "emailAddress": "tuan@gmail.com",
      "phoneNumber": "0903123456",
      "source": "Facebook Ads"
    },
    ...
  ]
}
```

### 5.2 Export Báo Cáo PDF

EspoCRM hỗ trợ export PDF qua template engine (Twig/DOCX). Quy trình:

1. **Tạo template PDF** trong EspoCRM (Admin → PDF Templates)
2. **Render PDF cho entity hoặc collection:**

```bash
# Xuất PDF cho danh sách lead
GET /Lead/action/export?format=pdf&templateId=template_id&where[0][type]=equals&where[0][attribute]=stage&where[0][value]=Lead Mới
```

3. **Output:** file PDF lưu vào Google Drive hoặc gửi qua email.

**Các loại báo cáo export:**
- Pipeline report (tuần/tháng) — PDF
- Agent performance (VyVy) — PDF
- Campaign ROI — PDF + CSV (raw data)
- Audit log summary — PDF

---

## Phần 6: Bảo Trì Hệ Thống

### 6.1 Data Hygiene

**Deduplication tự động** (chạy 02:00 Chủ Nhật hàng tuần):

```bash
# Tìm lead trùng SĐT (đã chuẩn hóa)
GET /Lead?select=phoneNumber&groupBy=phoneNumber&having[count][type]=greaterThan&having[count][value]=1
```

**Quy trình merge:**
1. Tìm lead trùng SĐT hoặc email (lowercase)
2. Giữ bản ghi cũ nhất (createdAt sớm nhất)
3. Merge behavioral data từ bản mới vào bản cũ
4. Ghi chú "Merged from lead_XXXXX"
5. Soft-delete bản trùng (giữ 30 ngày trước khi hard delete)

**Chuẩn hóa SĐT:**
- Format: `0xxxxxxxxx` (10 chữ số) hoặc `0xxxxxxxxxx` (11 chữ số)
- Tự động chuyển `+84` → `0`
- Loại bỏ khoảng trắng, dấu gạch ngang, dấu chấm
- Flag SĐT không hợp lệ (ít hơn 10 hoặc nhiều hơn 11 chữ số)

### 6.2 Backup Daily

**Backup database tự động 02:00 mỗi ngày:**

| Thành phần | Phương pháp | Nơi lưu | Retention |
|------------|-------------|---------|-----------|
| **Database (MySQL)** | `mysqldump` full DB | Google Drive + local server | 30 ngày |
| **Upload files** | `rsync` thư mục upload/ | Google Drive | 30 ngày |
| **Custom entities schema** | Export JSON via API | Git repository | Vĩnh viễn |
| **Workflow/BPMN config** | Export JSON via API | Git repository | Vĩnh viễn |

**Backup checklist hàng ngày:**
- [ ] mysqldump thành công (check exit code)
- [ ] File size > 1MB (không phải backup rỗng)
- [ ] Upload lên Google Drive thành công
- [ ] Gửi notification Telegram/Slack xác nhận

### 6.3 Audit Log Review

Review audit log định kỳ để phát hiện bất thường (theo `data-governance` skill):

| Tần suất | Nội dung | Cảnh Báo |
|----------|----------|----------|
| **Hàng ngày** | Kiểm tra alert: truy cập PII bất thường, >50 records/giờ, ngoài giờ HC | Gửi Slack ngay |
| **Hàng tuần** | Review toàn bộ log PII & Financial | Pattern bất thường → báo cáo |
| **Hàng tháng** | Tổng hợp + report cho LinhAn | Xu hướng, rủi ro |

**API lấy audit log:**

```bash
GET /AuditLog?where[0][type]=greaterThan&where[0][attribute]=createdAt&where[0][value]=2026-06-11
&orderBy=createdAt&order=desc&maxSize=100
```

### 6.4 Health Check Định Kỳ

`health_check` output chạy mỗi ngày:

```json
{
  "timestamp": "2026-06-18T02:00:00+07:00",
  "checks": {
    "apiStatus": "OK",
    "dbConnection": "OK",
    "backupStatus": "SUCCESS",
    "cronJobs": "ALL_RUNNING",
    "diskUsage": "45%",
    "lastDedupRun": "2026-06-15T02:00:00+07:00",
    "workflowErrors": 0,
    "pendingTasks": 12,
    "staleOpportunities": 3
  },
  "alerts": []
}
```

---

## Phần 7: Email Integration

### 7.1 Gửi Email Từ CRM

EspoCRM tích hợp email qua SMTP hoặc API (SendGrid/Mailchimp). Mọi email transactional gửi từ CRM:

| Loại Email | Trigger | Template | Tracking |
|------------|---------|----------|----------|
| **Welcome** | Lead created | `welcome-lead` | Open + Click |
| **Webinar Reminder** | 24h/1h before webinar | `webinar-reminder` | Open |
| **Proposal** | Stage → Gửi Proposal | `proposal-send` | Open + Click + Link |
| **Invoice** | Stage → Won | `invoice` | Open |
| **Re-engagement** | 30 ngày không hoạt động | `reengagement` | Open + Click |
| **NPS Survey** | Active Customer 90 ngày | `nps-survey` | Open + Click |

**Gửi email qua API:**

```json
POST /api/v1/Email
{
  "to": "tuan.nguyen@gmail.com",
  "subject": "Chào mừng đến với Hùng AAI",
  "body": "...",
  "isHtml": true,
  "parentType": "Lead",
  "parentId": "lead_12345",
  "status": "Sending"
}
```

### 7.2 Track Open/Click

EspoCRM tự động track open/click qua tracking pixel và link redirect. Dữ liệu tracking dùng để:

- **Lead scoring:** Mở email +5, click link +10
- **Automation trigger:** Nếu mở >3 lần nhưng không click → gửi email khác
- **A/B testing:** So sánh open rate giữa các subject line

---

## Phần 8: Checklist Vận Hành

### 8.1 Checklist Hàng Ngày

- [ ] **Pipeline đúng?** Kiểm tra tất cả lead được assign đúng agent. Lead mới > 24h chưa assign → flag.
- [ ] **Automation chạy?** Kiểm tra workflow log — 0 lỗi. Workflow có lỗi → fix ngay.
- [ ] **Báo cáo chính xác?** Dashboard số liệu khớp với raw data. Kiểm tra 3-5 record ngẫu nhiên.
- [ ] **Backup?** Xác nhận backup đêm qua thành công. File size > 1MB.
- [ ] **Alert audit log?** Kiểm tra không có truy cập PII bất thường.
- [ ] **Task pending?** Theo dõi task quá hạn của VyVy và NguyenNga.

### 8.2 Checklist Hàng Tuần

- [ ] **Deduplication:** Chạy dedup, merge lead trùng SĐT/email. Báo cáo số lượng merge.
- [ ] **Pipeline review:** So sánh pipeline value tuần này vs tuần trước. Stage nào đang tắc?
- [ ] **Agent performance:** Gửi báo cáo hiệu suất VyVy cho LinhAn.
- [ ] **Campaign ROI:** Cập nhật ROI từng campaign. Campaign nào CPA quá cao?
- [ ] **Audit log review:** Review toàn bộ log PII & Financial tuần qua.
- [ ] **Stale opportunities:** Kiểm tra opportunity ở stage > 14 ngày không chuyển stage.

### 8.3 Checklist Hàng Tháng

- [ ] **Data hygiene:** Chuẩn hóa SĐT, email toàn bộ lead. Flag invalid.
- [ ] **Xóa dữ liệu cũ:** Lead không tương tác > 24 tháng → hard delete. Lead > 6 tháng → anonymize.
- [ ] **Archive customer:** Customer ngừng > 12 tháng → archive.
- [ ] **Workflow audit:** Review tất cả workflow, vô hiệu hóa workflow không dùng.
- [ ] **Permission review:** Kiểm tra quyền agent — thu hồi quyền không còn cần.
- [ ] **API key rotation:** Đổi API key mỗi 90 ngày.
- [ ] **Báo cáo tháng:** Pipeline value, win rate, revenue, ROI — gửi LinhAn + AlexHormozi.

### 8.4 Checklist Hàng Quý

- [ ] **Pen-test cơ bản:** Kiểm tra lỗ hổng API, SQL injection, XSS.
- [ ] **DR test:** Test khôi phục từ backup (restore vào môi trường staging).
- [ ] **Schema review:** Trường nào không dùng 6 tháng → xóa khỏi schema.
- [ ] **Báo cáo quý:** Tổng hợp KPI, churn rate, LTV, NPS — trình ban giám đốc.

---

## Phần 9: Tích Hợp Với Hệ Thống

### 9.1 espocrm-mcp-minimal — Transport Layer

`espocrm-mcp-minimal` đóng vai trò **transport layer** giữa agent và EspoCRM REST API. Nó cung cấp các MCP tool (`espocrm`) mà agent gọi để tương tác với CRM.

**Flow:**

```
Agent (NguyenPhuoc)
    │
    ▼
espocrm-operations (skill này — logic + policy)
    │
    ▼
espocrm-mcp-minimal (MCP transport — REST API calls)
    │
    ▼
EspoCRM Instance (crm.hungaai.vn)
```

### 9.2 data-governance — Policy Layer

Mọi thao tác với EspoCRM qua skill này PHẢI tuân thủ chính sách từ `data-governance`:

- **PII access:** Chỉ agent có quyền mới đọc/ghi PII. Ghi audit log MỌI lần truy cập.
- **Data export:** Chỉ export sau phê duyệt của NguyenPhuoc. Export PII phải mã hóa.
- **Data deletion:** Tuân thủ NĐ 13/2023/NĐ-CP — xóa trong 72h từ yêu cầu hợp lệ.
- **Access control:** Least privilege — mỗi agent chỉ thấy entity được phân quyền.

### 9.3 Các Skill Liên Quan

| Skill | Mối Quan Hệ |
|-------|-------------|
| **funnel-pipeline-design** | Cung cấp `pipeline_config` và `pipeline_stages` → skill này triển khai trong CRM |
| **data-governance** | Cung cấp policy → skill này enforce khi thao tác CRM |
| **content-strategy** | Cung cấp content mapping → skill này tích hợp vào email automation |
| **lead-magnet-production** | Cung cấp lead magnet → skill này cấu hình delivery automation |
| **icp-persona-design** | Cung cấp ICP → skill này dùng để segment lead trong CRM |
| **positioning** | Cung cấp brand voice → skill này dùng trong email template |

### 9.4 Input/Output Flow

```
INPUT                          PROCESS                           OUTPUT
─────                          ───────                           ──────
crm_schema ──────────►  Thiết kế entity + field        ──►  workflow_config
pipeline_config ─────►  Cấu hình pipeline stages       ──►  dashboard_report
automation_rules ────►  Thiết lập BPMN workflow        ──►  health_check
                       Kiểm tra + validate
                       Triển khai API
                       Monitor + bảo trì
```

---

*Phiên bản 1.0.0-dev — đang trong giai đoạn phát triển và thử nghiệm.*

*Dựa trên EspoCRM REST API (GPL-3.0), marketingskills/revops (MIT), và OpenDataology/Data-governance (Apache-2.0).*

*Skill được duy trì bởi NguyenPhuoc (CRM Operations Lead) dưới sự giám sát của LinhAn (Compliance Manager). Tích hợp với espocrm-mcp-minimal (transport layer) và data-governance (policy layer).*
