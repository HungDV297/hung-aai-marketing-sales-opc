# Mô Hình Dữ Liệu CRM — 10 Entity

## 1. Lead (Khách hàng tiềm năng)

| Field | Type | Bắt buộc | Mô tả |
|-------|------|----------|-------|
| id | UUID | ✓ | Khóa chính |
| firstName | String(100) | ✓ | Tên |
| lastName | String(100) | ✓ | Họ |
| email | String(255) | ✓ | Email (duy nhất) |
| phone | String(20) | | Số điện thoại |
| company | String(200) | | Tên công ty |
| title | String(150) | | Chức danh |
| sourceId | String(50) | ✓ | Nguồn (SRC-FB-ORG, SRC-GG-ADS, ...) |
| campaignId | String(50) | | Chiến dịch (CAMP-YYYY-NNN) |
| leadMagnetId | String(50) | | Lead Magnet (LM-CAMP-YYYY-NNN-NNN) |
| contentId | String(50) | | Content (CNT-CAMP-YYYY-NNN-NNN) |
| status | Enum | ✓ | New, Captured, Validated, Enriched, Scored, MQL, Nurture, Rejected |
| score | Integer(0-100) | | Điểm số lead |
| scoreReason | String(500) | | Lý do chấm điểm |
| assignedTo | UUID | | Nhân viên phụ trách |
| assignedTeam | Enum | | Marketing, Sales, CS |
| createdAt | DateTime | ✓ | Ngày tạo |
| updatedAt | DateTime | ✓ | Ngày cập nhật |
| convertedAt | DateTime | | Ngày chuyển đổi thành MQL |
| convertedToContactId | UUID | | Liên kết đến Contact |
| convertedToAccountId | UUID | | Liên kết đến Account |
| convertedToOpportunityId | UUID | | Liên kết đến Opportunity |
| isDeleted | Boolean | | Soft delete |
| tags | String[] | | Thẻ phân loại |
| notes | Text | | Ghi chú nội bộ |

## 2. Contact (Liên hệ)

| Field | Type | Bắt buộc | Mô tả |
|-------|------|----------|-------|
| id | UUID | ✓ | Khóa chính |
| accountId | UUID | ✓ | Liên kết đến Account |
| firstName | String(100) | ✓ | Tên |
| lastName | String(100) | ✓ | Họ |
| email | String(255) | ✓ | Email |
| phone | String(20) | | Số điện thoại |
| mobilePhone | String(20) | | Di động |
| title | String(150) | | Chức danh |
| department | String(100) | | Phòng ban |
| isPrimary | Boolean | | Liên hệ chính |
| reportsTo | UUID | | Báo cáo cho Contact nào |
| sourceId | String(50) | ✓ | Nguồn gốc |
| leadId | UUID | | Lead gốc |
| description | Text | | Mô tả |
| createdAt | DateTime | ✓ | Ngày tạo |
| updatedAt | DateTime | ✓ | Ngày cập nhật |
| isDeleted | Boolean | | Soft delete |

## 3. Account (Tài khoản / Công ty)

| Field | Type | Bắt buộc | Mô tả |
|-------|------|----------|-------|
| id | UUID | ✓ | Khóa chính |
| name | String(255) | ✓ | Tên công ty |
| website | String(255) | | Website |
| phone | String(20) | | Điện thoại |
| fax | String(20) | | Fax |
| emailAddress | String(255) | | Email công ty |
| taxId | String(50) | | Mã số thuế |
| industry | Enum | | Ngành nghề |
| type | Enum | | Customer, Partner, Prospect, Reseller |
| annualRevenue | Decimal(18,2) | | Doanh thu hàng năm |
| numberOfEmployees | Integer | | Số nhân viên |
| billingAddressStreet | Text | | Địa chỉ thanh toán |
| billingAddressCity | String(100) | | Thành phố |
| billingAddressState | String(100) | | Tỉnh/Tiểu bang |
| billingAddressCountry | String(100) | | Quốc gia |
| shippingAddress | Text | | Địa chỉ giao hàng |
| description | Text | | Mô tả |
| assignedTo | UUID | | Nhân viên phụ trách |
| createdAt | DateTime | ✓ | Ngày tạo |
| updatedAt | DateTime | ✓ | Ngày cập nhật |
| isDeleted | Boolean | | Soft delete |

## 4. Opportunity (Cơ hội)

| Field | Type | Bắt buộc | Mô tả |
|-------|------|----------|-------|
| id | UUID | ✓ | Khóa chính |
| name | String(255) | ✓ | Tên cơ hội |
| accountId | UUID | ✓ | Liên kết đến Account |
| contactId | UUID | | Liên kết đến Contact chính |
| leadId | UUID | | Lead gốc |
| amount | Decimal(18,2) | ✓ | Giá trị |
| currency | String(3) | ✓ | VND/USD |
| stage | Enum | ✓ | MQL → Contacted → MeetingDone → ProposalSent → Negotiation → ClosedWon → ClosedLost |
| probability | Integer(0-100) | | % Xác suất |
| expectedCloseDate | Date | | Ngày dự kiến đóng |
| closedAt | DateTime | | Ngày đóng thực tế |
| lostReason | String(500) | | Lý do mất (khi ClosedLost) |
| lostReasonDetail | Text | | Chi tiết lý do mất |
| competitorInfo | Text | | Thông tin đối thủ |
| campaignId | String(50) | | Chiến dịch gốc |
| assignedTo | UUID | ✓ | Nhân viên phụ trách |
| createdAt | DateTime | ✓ | Ngày tạo |
| updatedAt | DateTime | ✓ | Ngày cập nhật |
| isDeleted | Boolean | | Soft delete |

## 5. Campaign (Chiến dịch)

| Field | Type | Bắt buộc | Mô tả |
|-------|------|----------|-------|
| id | UUID | ✓ | Khóa chính |
| campaignId | String(50) | ✓ | Mã chiến dịch (CAMP-YYYY-NNN) |
| name | String(255) | ✓ | Tên chiến dịch |
| type | Enum | ✓ | Email, Social, Ads, Event, Content, Webinar |
| channel | String(100) | | Kênh: Facebook, Google, LinkedIn, Email, ... |
| status | Enum | ✓ | Planning, Active, Paused, Completed, Cancelled |
| startDate | Date | ✓ | Ngày bắt đầu |
| endDate | Date | | Ngày kết thúc |
| budget | Decimal(18,2) | | Ngân sách |
| actualCost | Decimal(18,2) | | Chi phí thực tế |
| targetAudience | Text | | Đối tượng mục tiêu |
| goals | Text | | Mục tiêu |
| kpiLeads | Integer | | KPI số lượng Lead |
| kpiMQL | Integer | | KPI số lượng MQL |
| kpiRevenue | Decimal(18,2) | | KPI doanh thu |
| totalLeads | Integer | | Tổng Lead thu được |
| totalMQL | Integer | | Tổng MQL |
| totalOpportunities | Integer | | Tổng Cơ hội |
| totalRevenue | Decimal(18,2) | | Tổng doanh thu |
| roi | Decimal(5,2) | | ROI (%) |
| assignedTo | UUID | ✓ | Người phụ trách |
| createdAt | DateTime | ✓ | Ngày tạo |
| updatedAt | DateTime | ✓ | Ngày cập nhật |
| isDeleted | Boolean | | Soft delete |

## 6. Product (Sản phẩm)

| Field | Type | Bắt buộc | Mô tả |
|-------|------|----------|-------|
| id | UUID | ✓ | Khóa chính |
| name | String(255) | ✓ | Tên sản phẩm |
| code | String(50) | ✓ | Mã sản phẩm (duy nhất) |
| type | Enum | ✓ | Service, Physical, Digital, Subscription |
| category | String(100) | | Danh mục |
| unitPrice | Decimal(18,2) | ✓ | Đơn giá |
| costPrice | Decimal(18,2) | | Giá vốn |
| taxRate | Decimal(5,2) | | Thuế suất (%) |
| description | Text | | Mô tả |
| isActive | Boolean | ✓ | Đang bán |
| createdAt | DateTime | ✓ | Ngày tạo |
| updatedAt | DateTime | ✓ | Ngày cập nhật |
| isDeleted | Boolean | | Soft delete |

## 7. Task (Công việc)

| Field | Type | Bắt buộc | Mô tả |
|-------|------|----------|-------|
| id | UUID | ✓ | Khóa chính |
| subject | String(255) | ✓ | Tiêu đề |
| description | Text | | Mô tả |
| status | Enum | ✓ | NotStarted, InProgress, Completed, Canceled |
| priority | Enum | ✓ | Low, Normal, High, Urgent |
| dueDate | DateTime | | Hạn hoàn thành |
| dateCompleted | DateTime | | Ngày hoàn thành |
| assignedTo | UUID | ✓ | Người thực hiện |
| parentType | Enum | | Lead, Contact, Account, Opportunity, Case |
| parentId | UUID | | ID bản ghi liên quan |
| createdAt | DateTime | ✓ | Ngày tạo |
| updatedAt | DateTime | ✓ | Ngày cập nhật |
| isDeleted | Boolean | | Soft delete |

## 8. Meeting (Cuộc họp)

| Field | Type | Bắt buộc | Mô tả |
|-------|------|----------|-------|
| id | UUID | ✓ | Khóa chính |
| subject | String(255) | ✓ | Chủ đề |
| description | Text | | Mô tả / Agenda |
| status | Enum | ✓ | Scheduled, Held, NotHeld, Canceled |
| dateStart | DateTime | ✓ | Thời gian bắt đầu |
| dateEnd | DateTime | ✓ | Thời gian kết thúc |
| location | String(255) | | Địa điểm / Link |
| type | Enum | | PhoneCall, VideoCall, InPerson, Online |
| assignedTo | UUID | ✓ | Người tổ chức |
| attendees | UUID[] | | Danh sách người tham dự |
| parentType | Enum | | Lead, Contact, Account, Opportunity, Case |
| parentId | UUID | | ID bản ghi liên quan |
| meetingNotes | Text | | Biên bản cuộc họp |
| createdAt | DateTime | ✓ | Ngày tạo |
| updatedAt | DateTime | ✓ | Ngày cập nhật |
| isDeleted | Boolean | | Soft delete |

## 9. Case (Yêu cầu hỗ trợ)

| Field | Type | Bắt buộc | Mô tả |
|-------|------|----------|-------|
| id | UUID | ✓ | Khóa chính |
| number | String(20) | ✓ | Mã Case (CAS-YYYY-NNNNN) |
| subject | String(255) | ✓ | Tiêu đề |
| description | Text | ✓ | Mô tả vấn đề |
| status | Enum | ✓ | New, Assigned, InProgress, PendingCustomer, Resolved, Closed, Reopened |
| priority | Enum | ✓ | Low, Normal, High, Urgent, Critical |
| type | Enum | | Complaint, Question, Bug, FeatureRequest, Other |
| origin | Enum | | Email, Phone, Chat, Portal, SocialMedia |
| accountId | UUID | ✓ | Liên kết đến Account |
| contactId | UUID | | Liên kết đến Contact |
| opportunityId | UUID | | Liên kết đến Opportunity |
| assignedTo | UUID | | Nhân viên xử lý |
| resolution | Text | | Giải pháp |
| timeToResolution | Integer | | Thời gian xử lý (phút) |
| satisfactionScore | Integer(1-5) | | Điểm hài lòng |
| createdAt | DateTime | ✓ | Ngày tạo |
| updatedAt | DateTime | ✓ | Ngày cập nhật |
| closedAt | DateTime | | Ngày đóng |
| isDeleted | Boolean | | Soft delete |

## 10. Onboarding & Customer Health

### Onboarding

| Field | Type | Bắt buộc | Mô tả |
|-------|------|----------|-------|
| id | UUID | ✓ | Khóa chính |
| accountId | UUID | ✓ | Liên kết đến Account |
| contactId | UUID | | Liên hệ phụ trách |
| opportunityId | UUID | | Cơ hội gốc |
| status | Enum | ✓ | NotStarted, InProgress, Completed, Delayed, Cancelled |
| startDate | Date | ✓ | Ngày bắt đầu |
| targetCompletionDate | Date | | Ngày mục tiêu |
| completedDate | Date | | Ngày hoàn thành |
| assignedTo | UUID | ✓ | CS phụ trách |
| stepList | JSON | | Danh sách bước onboarding |
| currentStep | Integer | | Bước hiện tại |
| notes | Text | | Ghi chú |
| createdAt | DateTime | ✓ | Ngày tạo |
| updatedAt | DateTime | ✓ | Ngày cập nhật |

### CustomerHealth

| Field | Type | Bắt buộc | Mô tả |
|-------|------|----------|-------|
| id | UUID | ✓ | Khóa chính |
| accountId | UUID | ✓ | Liên kết đến Account (unique) |
| healthScore | Integer(0-100) | ✓ | Điểm sức khỏe |
| healthStatus | Enum | ✓ | Healthy, AtRisk, Critical, Churned |
| lastActivityDate | DateTime | | Ngày hoạt động cuối |
| totalTickets | Integer | | Tổng số ticket |
| openTickets | Integer | | Số ticket đang mở |
| avgResponseTime | Integer | | Thời gian phản hồi TB (phút) |
| npsScore | Integer(0-10) | | Điểm NPS gần nhất |
| productUsageRate | Decimal(5,2) | | Tỷ lệ sử dụng (%) |
| renewalProbability | Decimal(5,2) | | Xác suất gia hạn (%) |
| churnRisk | Enum | | Low, Medium, High, VeryHigh |
| lastHealthUpdate | DateTime | ✓ | Cập nhật cuối |
| notes | Text | | Ghi chú |
| createdAt | DateTime | ✓ | Ngày tạo |
| updatedAt | DateTime | ✓ | Ngày cập nhật |
