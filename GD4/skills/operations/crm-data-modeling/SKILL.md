---
name: crm-data-modeling
description: "Thiết kế mô hình dữ liệu CRM cho hệ sinh thái Auto & AI Trading: entities, relationships, custom fields, và schema cho EspoCRM"
version: 1.0.0-dev
agent: NguyenPhuoc
category: Operations/CRM
tools:
  - espocrm
inputs:
  - business_requirements
  - funnel_stages
  - product_catalog
outputs:
  - crm_schema
  - entity_diagram
  - field_specifications
---

# CRM Data Modeling — Thiết kế Mô hình Dữ liệu CRM

## Tổng quan

Skill này định nghĩa mô hình dữ liệu CRM cho hệ sinh thái **Auto & AI Trading**, triển khai trên nền tảng **EspoCRM**. Mục tiêu là xây dựng một schema chuẩn hóa, có khả năng mở rộng, phục vụ toàn bộ vòng đời khách hàng từ thu thập lead đến chốt sale và chăm sóc hậu mãi.

Skill được thiết kế bởi **NguyenPhuoc** (Operations/CRM), version `1.0.0-dev`.

---

## 1. Entities Chính

Hệ thống CRM gồm **10 entity** chính, mỗi entity đảm nhận một vai trò cụ thể trong hệ sinh thái:

### 1.1. Lead
- **Mục đích**: Ghi nhận đầu mối tiềm năng từ các kênh marketing (Facebook Ads, Zalo, Google, referral, website, sự kiện).
- **Nguồn dữ liệu**: Form landing page, import CSV, API từ các nền tảng quảng cáo, nhập tay từ sales.

### 1.2. Contact
- **Mục đích**: Lưu trữ thông tin khách hàng đã được xác thực (qualified lead chuyển thành).
- **Đặc điểm**: Mỗi Contact có thể có nhiều Opportunity, nhiều giao dịch.

### 1.3. Account (Tùy chọn)
- **Mục đích**: Nhóm nhiều Contact thuộc cùng một tổ chức/doanh nghiệp.
- **Ghi chú**: Có thể bỏ qua nếu mô hình B2C là chủ đạo. Với B2B (bán Enterprise), nên giữ lại.

### 1.4. Opportunity
- **Mục đích**: Theo dõi cơ hội bán hàng — từ lúc Contact quan tâm sản phẩm đến khi chốt deal.
- **Pipeline**: Liên kết với các stage từ `funnel-pipeline-design`.

### 1.5. Product
- **Mục đích**: Danh mục sản phẩm/dịch vụ của Auto & AI Trading.
- **Phân cấp**: Product Line → Product Family → Product SKU.

### 1.6. Campaign
- **Mục đích**: Quản lý chiến dịch marketing (Facebook Ads, Google Ads, Email, Zalo, sự kiện).
- **Liên kết**: Campaign → Lead (1:N), theo dõi ROI và tỷ lệ chuyển đổi.

### 1.7. Email
- **Mục đích**: Lưu trữ và theo dõi email gửi/nhận với Lead và Contact.
- **Tích hợp**: EspoCRM built-in Email entity, liên kết qua IMAP/SMTP.

### 1.8. Meeting
- **Mục đích**: Lịch hẹn tư vấn, demo sản phẩm với khách hàng.
- **Tích hợp**: Google Calendar / Outlook.

### 1.9. Call
- **Mục đích**: Ghi nhận cuộc gọi tư vấn, chăm sóc khách hàng.
- **Tích hợp**: Có thể liên kết với tổng đài VoIP hoặc ghi nhận thủ công.

### 1.10. Document
- **Mục đích**: Lưu trữ tài liệu liên quan: hợp đồng, báo giá, proposal, tài liệu kỹ thuật.
- **Liên kết**: Đính kèm vào Lead, Contact, Opportunity, Account.

---

## 2. Lead Entity — Chi tiết

### 2.1. Trường mặc định (EspoCRM built-in)

| Trường | Kiểu dữ liệu | Mô tả |
|---|---|---|
| `name` | Varchar(255) | Họ tên lead |
| `emailAddress` | Email | Email (lowercase) |
| `phoneNumber` | Phone | SĐT định dạng +84 xxx xxx xxx |
| `title` | Varchar(255) | Chức danh (nếu có) |
| `description` | Text | Ghi chú từ sales |

### 2.2. Trường tùy chỉnh (Custom Fields)

| Trường | Kiểu dữ liệu | Giá trị / Ghi chú |
|---|---|---|
| `source` | Enum | `Facebook Ads`, `Google Ads`, `Zalo`, `Referral`, `Website`, `Event`, `Cold Call`, `Other` |
| `status` | Enum | `Mới`, `Đã liên hệ`, `Đang tư vấn`, `Qualified`, `Disqualified` |
| `score` | Integer (0–100) | Điểm đánh giá chất lượng lead, tính tự động qua rule engine |
| `utmSource` | Varchar(100) | utm_source từ URL marketing |
| `utmMedium` | Varchar(100) | utm_medium |
| `utmCampaign` | Varchar(100) | utm_campaign |
| `utmTerm` | Varchar(100) | utm_term |
| `utmContent` | Varchar(100) | utm_content |
| `assignedUserId` | Link (User) | Người phụ trách lead |
| `campaignId` | Link (Campaign) | Chiến dịch nguồn |
| `createdFrom` | Varchar(50) | Nền tảng tạo lead: `API`, `Form`, `Manual`, `Import` |
| `tradingExperience` | Enum | `Chưa có`, `< 1 năm`, `1-3 năm`, `3-5 năm`, `> 5 năm` — mức độ kinh nghiệm giao dịch |
| `currentBroker` | Varchar(100) | Sàn broker hiện tại khách hàng đang dùng |
| `mql5Knowledge` | Enum | `Chưa biết`, `Cơ bản`, `Trung bình`, `Thành thạo` — mức độ hiểu biết về MQL5 |
| `referralSourceDetail` | Varchar(255) | Chi tiết nguồn giới thiệu (nếu source=Referral) |
| `zaloId` | Varchar(50) | ID Zalo của lead |
| `facebookProfile` | Varchar(255) | Link Facebook profile |

### 2.3. Vòng đời Lead (Status Flow)

```
Mới ──→ Đã liên hệ ──→ Đang tư vấn ──→ Qualified ──→ (Convert → Contact)
  │                                              │
  └──────────── Disqualified (bất kỳ stage) ◄────┘
```

- **Mới**: Vừa vào hệ thống, chưa có tương tác.
- **Đã liên hệ**: Sales đã gọi/nhắn tin lần đầu.
- **Đang tư vấn**: Đang trong quá trình trao đổi, demo sản phẩm.
- **Qualified**: Đủ điều kiện → chuyển thành Contact + Opportunity.
- **Disqualified**: Không phù hợp (không nhu cầu, sai đối tượng, không liên lạc được sau N lần).

---

## 3. Contact Entity — Chi tiết

### 3.1. Quy tắc chuyển đổi

Khi Lead đạt trạng thái **Qualified**, hệ thống tự động (hoặc thủ công) tạo Contact với các rule:
- Copy toàn bộ thông tin cá nhân từ Lead.
- Tạo liên kết Lead → Contact (1:1) qua trường `leadId`.
- Xóa Lead khỏi pipeline marketing, chuyển sang pipeline sales.

### 3.2. Trường mở rộng từ Contact

| Trường | Kiểu dữ liệu | Mô tả |
|---|---|---|
| `leadId` | Link (Lead) | Tham chiếu đến Lead gốc |
| `purchaseHistory` | Text / JSON | Lịch sử mua hàng (sản phẩm, ngày mua, giá trị) |
| `usedProducts` | Link Multiple (Product) | Danh sách sản phẩm đã sử dụng |
| `totalRevenue` | Currency | Tổng giá trị đã chi tiêu |
| `lifetimeValue` | Currency | Giá trị vòng đời khách hàng (LTV) |
| `firstPurchaseDate` | Date | Ngày mua đầu tiên |
| `lastPurchaseDate` | Date | Ngày mua gần nhất |
| `productInterest` | Multi-Enum | Dòng sản phẩm quan tâm: `MQL5`, `OPC`, `Custom Bot` |
| `zaloId` | Varchar(50) | Kế thừa từ Lead |
| `facebookProfile` | Varchar(255) | Kế thừa từ Lead |

---

## 4. Opportunity Entity — Chi tiết

### 4.1. Trường chính

| Trường | Kiểu dữ liệu | Mô tả |
|---|---|---|
| `name` | Varchar(255) | Tên cơ hội (tự động sinh: [Product] - [Contact]) |
| `contactId` | Link (Contact) | Liên kết Contact |
| `accountId` | Link (Account) | Liên kết Account (nếu có) |
| `stage` | Enum | Pipeline stage (từ `funnel-pipeline-design`) |
| `amount` | Currency | Giá trị deal (VNĐ) |
| `probability` | Integer (%) | Xác suất chốt (0–100%), tự động theo stage |
| `expectedCloseDate` | Date | Ngày dự kiến chốt |
| `closeDate` | Date | Ngày chốt thực tế |
| `productLine` | Enum | `MQL5`, `OPC`, `Custom Bot` |
| `productIds` | Link Multiple (Product) | Sản phẩm cụ thể trong deal |
| `lossReason` | Varchar(255) | Lý do thua (nếu stage = Closed Lost) |
| `competitor` | Varchar(100) | Đối thủ cạnh tranh (nếu có) |

### 4.2. Pipeline Stages (Liên kết từ funnel-pipeline-design)

Các stage cụ thể sẽ được đồng bộ từ skill `funnel-pipeline-design`. Mặc định gồm:

```
Prospecting → Qualification → Needs Analysis → Proposal → Negotiation → Closed Won / Closed Lost
```

Mỗi stage có `probability` mặc định tăng dần.

---

## 5. Product Catalog

### 5.1. Cấu trúc Product

| Trường | Kiểu dữ liệu | Mô tả |
|---|---|---|
| `name` | Varchar(255) | Tên sản phẩm |
| `sku` | Varchar(50) | Mã SKU |
| `productLine` | Enum | `MQL5`, `OPC`, `Custom Bot` |
| `tier` | Enum | `Basic`, `Pro`, `Elite`, `Entry`, `Team`, `Enterprise`, `Starter` |
| `price` | Currency | Giá niêm yết |
| `currency` | Varchar(3) | `VND` / `USD` |
| `description` | Text | Mô tả sản phẩm |
| `features` | Text / JSON | Danh sách tính năng |
| `isActive` | Boolean | Đang kinh doanh? |
| `recurringType` | Enum | `One-time`, `Monthly`, `Annual` |
| `category` | Enum | `EA`, `Indicator`, `Signal`, `OPC Server`, `Custom Dev`, `Training` |

### 5.2. Danh mục sản phẩm (Product Line)

#### MQL5 Product Line
| Tier | Tên sản phẩm | Mô tả |
|---|---|---|
| Basic | MQL5 Basic Package | EA cơ bản + Indicator cơ bản |
| Pro | MQL5 Pro Suite | EA nâng cao + Indicator premium + Signal |
| Elite | MQL5 Elite Suite | Toàn bộ EA/Indicator + Copy Trade + Ưu tiên support |

#### OPC Product Line
| Tier | Tên sản phẩm | Mô tả |
|---|---|---|
| Entry | OPC Entry License | 1 server OPC, 5 thiết bị |
| Team | OPC Team License | 3 server OPC, 20 thiết bị |
| Enterprise | OPC Enterprise | Không giới hạn server, custom integration |

#### Custom Bot Product Line
| Tier | Tên sản phẩm | Mô tả |
|---|---|---|
| Starter | Custom Bot Starter | 1 bot theo yêu cầu, chiến lược đơn giản |
| Pro | Custom Bot Pro | 3 bot, backtest, tối ưu hóa |
| Enterprise | Custom Bot Enterprise | Không giới hạn bot, AI strategy, dedicated server |

---

## 6. Custom Fields — Tổng hợp

### 6.1. Trường về Kinh nghiệm & Kiến thức

| Trường | Entity | Kiểu | Mô tả |
|---|---|---|---|
| `tradingExperience` | Lead, Contact | Enum | Kinh nghiệm giao dịch |
| `currentBroker` | Lead, Contact | Varchar(100) | Broker hiện tại |
| `mql5Knowledge` | Lead, Contact | Enum | Mức độ hiểu biết MQL5 |

### 6.2. Trường về Kênh & Nguồn

| Trường | Entity | Kiểu | Mô tả |
|---|---|---|---|
| `referralSourceDetail` | Lead, Contact | Varchar(255) | Chi tiết người giới thiệu |
| `zaloId` | Lead, Contact | Varchar(50) | Zalo ID |
| `facebookProfile` | Lead, Contact | Varchar(255) | Link Facebook cá nhân |

### 6.3. Trường UTM & Tracking

| Trường | Entity | Kiểu | Mô tả |
|---|---|---|---|
| `utmSource` | Lead | Varchar(100) | Nguồn UTM |
| `utmMedium` | Lead | Varchar(100) | Phương tiện UTM |
| `utmCampaign` | Lead | Varchar(100) | Chiến dịch UTM |
| `utmTerm` | Lead | Varchar(100) | Từ khóa UTM |
| `utmContent` | Lead | Varchar(100) | Nội dung quảng cáo UTM |
| `score` | Lead | Integer | Điểm chất lượng lead |

---

## 7. Relationships — Sơ đồ Quan hệ

```
┌──────────┐      1:1      ┌───────────┐      1:N      ┌──────────────┐
│   Lead   │ ────────────→ │  Contact  │ ────────────→ │  Opportunity │
└────┬─────┘               └─────┬─────┘               └──────┬───────┘
     │ 1:N                       │                            │ N:M
     ↓                           │                            ↓
┌──────────┐                     │                     ┌───────────┐
│ Campaign │                     │                     │  Product  │
└──────────┘                     │                     └───────────┘
                                 │ 1:1 (tùy chọn)
                                 ↓
                          ┌───────────┐
                          │  Account  │
                          └───────────┘
```

### 7.1. Chi tiết Relationships

| Relationship | Loại | Mô tả |
|---|---|---|
| Campaign → Lead | 1:N | Một chiến dịch sinh nhiều lead |
| Lead → Contact | 1:1 | Lead qualified chuyển thành Contact |
| Contact → Opportunity | 1:N | Một khách hàng có nhiều cơ hội bán |
| Opportunity → Product | N:M | Một deal có thể chứa nhiều sản phẩm, một sản phẩm xuất hiện trong nhiều deal |
| Contact → Account | N:1 | Nhiều Contact thuộc một Account (B2B) |
| Contact → Email | 1:N | Liên kết email trao đổi |
| Contact → Meeting | 1:N | Lịch hẹn với khách hàng |
| Contact → Call | 1:N | Lịch sử cuộc gọi |
| Lead/Contact/Opportunity → Document | N:M | Tài liệu đính kèm |

---

## 8. Data Standards — Tiêu chuẩn Dữ liệu

### 8.1. Định dạng Số điện thoại

- Chuẩn quốc tế: `+84 xxx xxx xxx`
- Loại bỏ khoảng trắng, dấu gạch ngang, dấu ngoặc.
- Không chấp nhận số không hợp lệ (< 10 chữ số).

### 8.2. Định dạng Email

- Luôn lưu ở dạng **lowercase**.
- Trim khoảng trắng đầu/cuối.
- Validate regex cơ bản: `^[a-z0-9._%+-]+@[a-z0-9.-]+\.[a-z]{2,}$`.

### 8.3. Định dạng Tên

- Viết hoa chữ cái đầu mỗi từ.
- Ví dụ: `Nguyễn Văn Phước` (không phải `NGUYỄN VĂN PHƯỚC` hay `nguyễn văn phước`).

### 8.4. Định dạng Ngày tháng

- Chuẩn ISO 8601: `YYYY-MM-DD`.
- Múi giờ: `Asia/Ho_Chi_Minh` (UTC+7).

### 8.5. Định dạng Tiền tệ

- Ưu tiên VNĐ cho giao dịch nội địa.
- USD cho giao dịch quốc tế (MQL5 Market).
- Lưu trữ số nguyên (đơn vị nhỏ nhất): VNĐ hoặc USD cents.

---

## 9. Integration — Tích hợp

### 9.1. Tích hợp với funnel-pipeline-design

- **Stage mapping**: Các stage trong Opportunity entity phải khớp với định nghĩa từ skill `funnel-pipeline-design`.
- **Probability mapping**: Mỗi stage có `probability` mặc định.
- **Validation rule**: Không cho phép chuyển stage skip bước (trừ trường hợp đặc biệt).

### 9.2. Tích hợp với data-governance

- **Quyền truy cập**: Áp dụng role-based access control từ `data-governance`.
- **Data retention**: Tuân thủ chính sách lưu trữ dữ liệu.
- **Audit log**: Tất cả thay đổi trên entity chính phải được ghi log.
- **GDPR/CCPA**: Cơ chế xóa dữ liệu cá nhân khi khách hàng yêu cầu.

### 9.3. Tích hợp với EspoCRM API

- Sử dụng EspoCRM REST API để CRUD entities.
- Webhook cho các sự kiện: Lead created, Lead qualified, Opportunity stage changed, Deal won/lost.
- Formula/Sandbox script để tự động hóa rule engine.

---

## 10. Checklist — Kiểm tra Triển khai

Trước khi đưa vào production, xác nhận các mục sau:

### 10.1. Entities
- [ ] Tất cả 10 entity đã được tạo trong EspoCRM?
- [ ] Entity `Account` có cần thiết không? Nếu B2C, có thể bỏ.
- [ ] Entity `Product` đã có đủ 3 product line (MQL5, OPC, Custom Bot)?

### 10.2. Relationships
- [ ] Campaign → Lead (1:N) đã thiết lập?
- [ ] Lead → Contact (1:1) converter đã hoạt động?
- [ ] Contact → Opportunity (1:N) đã liên kết đúng?
- [ ] Opportunity → Product (N:M) đã cấu hình?
- [ ] Các relationship với Email, Meeting, Call, Document đã sẵn sàng?

### 10.3. Custom Fields
- [ ] Tất cả custom fields (trading_experience, current_broker, mql5_knowledge, etc.) đã được thêm vào entity tương ứng?
- [ ] Trường `score` có rule engine tự động tính điểm?
- [ ] UTM tags đầy đủ (5 trường)?

### 10.4. Data Standards
- [ ] Validation rule cho SĐT (+84...) đã áp dụng?
- [ ] Email tự động lowercase khi lưu?
- [ ] Tên tự động capitalize?
- [ ] Ngày tháng dùng ISO 8601?

### 10.5. Integration Test
- [ ] API test: Tạo Lead → Convert sang Contact → Tạo Opportunity?
- [ ] Webhook test: Lead created event có trigger đúng?
- [ ] Kết nối với `funnel-pipeline-design` — stage map có khớp?
- [ ] Kết nối với `data-governance` — phân quyền có đúng?
- [ ] Import CSV 100 leads — không lỗi, không trùng?

### 10.6. Documentation
- [ ] Entity Relationship Diagram (ERD) đã được vẽ?
- [ ] Field specifications document đã hoàn thiện?
- [ ] API documentation cho developer?

---

## Phiên bản & Lịch sử

| Version | Date | Author | Changes |
|---|---|---|---|
| 1.0.0-dev | 2026-06-18 | NguyenPhuoc | Khởi tạo: Định nghĩa 10 entities, relationships, custom fields, data standards, integration points, checklist |

---

## Tham chiếu chéo

- **funnel-pipeline-design**: Định nghĩa pipeline stages và probability mapping.
- **data-governance**: Chính sách phân quyền, bảo mật, data retention.
- **EspoCRM Documentation**: https://docs.espocrm.com/
