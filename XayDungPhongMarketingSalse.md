# KẾ HOẠCH XÂY PHÒNG MARKETING – SALES TRÊN HERMES

## 1. Chốt định hướng

Không nên xây một “phòng Marketing” chỉ để viết bài và đăng mạng xã hội.

Nên xây thành:

> **Growth & Revenue Operations – Phòng Tăng trưởng và Doanh thu**

Phòng này chịu trách nhiệm toàn bộ hành trình:

**Thị trường → Nội dung → Lead → CRM → Tư vấn → Bán hàng → Chăm sóc → Gia hạn → Giới thiệu**

Mục tiêu gồm:

1. Tạo khách hàng tiềm năng đúng đối tượng.
2. Chuyển lead thành doanh thu.
3. Không thất thoát dữ liệu khách hàng.
4. Đo được hiệu quả từng kênh và chiến dịch.
5. Tự động hóa các tác vụ lặp lại.
6. Xây thành một hệ thống mẫu để sau này chuyển giao cho SME, OPC và các công ty khác.

---

# 2. Kiến trúc tổng thể

```text
                    HÙNG AAI
         Chiến lược – Sản phẩm – Phê duyệt
                         │
                         ▼
                    LINH AN
        Head of Growth & Revenue Operations
                         │
       ┌─────────────────┼──────────────────┐
       ▼                 ▼                  ▼
 Marketing Strategy   Content Engine    Sales Operations
       │                 │                  │
       └──────────────┬──┴───────────────┬──┘
                      ▼                  ▼
                   CRM/RevOps      Customer Success
                      │                  │
                      └─────────┬────────┘
                                ▼
                        Analytics & Automation
```

LinhAn không trực tiếp làm hết. LinhAn là người:

* Phân rã mục tiêu.
* Giao việc cho Agent.
* Kiểm tra đầu ra.
* Theo dõi KPI.
* Báo cáo cho bạn.
* Đề xuất tối ưu.
* Không tự ý thay đổi giá, chạy quảng cáo hoặc công bố cam kết tài chính.

---

# 3. Cơ cấu Agent đề xuất

## Giai đoạn đầu: dùng 5 vai trò

| Vai trò                | Agent đề xuất           | Trách nhiệm                                                          |
| ---------------------- | ----------------------- | -------------------------------------------------------------------- |
| Head of Growth         | **LinhAn**              | Điều phối toàn phòng, quản lý KPI, chiến dịch và Kanban              |
| Growth Strategist      | **TuanHa** hiện có      | Nghiên cứu thị trường, khách hàng, offer, funnel, đối thủ            |
| Technical Growth       | **NguyenLinh**          | CRM, website, landing page, tracking, API, n8n                       |
| Content Operations     | Agent mới hoặc subagent | Lịch nội dung, viết bài, video script, tái sử dụng nội dung          |
| Sales & CRM Operations | Agent mới               | Quản lý lead, lead scoring, follow-up, lịch tư vấn, báo cáo pipeline |

## Giai đoạn sau bổ sung

* Ads Performance Agent.
* SEO Agent.
* Email Marketing Agent.
* Customer Success Agent.
* Partnership/Affiliate Agent.
* Data Analyst Agent.

Không nên tạo 10 Agent ngay từ đầu. Trước tiên phải chứng minh được quy trình bán hàng hoạt động.

---

# 4. CRM và repo quản lý hệ thống

## 4.1. Phân biệt rõ hai thành phần

### CRM

Dùng để lưu:

* Lead.
* Khách hàng.
* Lịch sử tương tác.
* Cơ hội bán hàng.
* Đơn hàng.
* Sản phẩm quan tâm.
* Trạng thái tư vấn.
* Công việc tiếp theo.
* Giá trị giao dịch.

### Git repository

Dùng để lưu:

* Cấu hình CRM.
* Docker Compose.
* Schema dữ liệu.
* Workflow n8n.
* Prompt Agent.
* SOP Marketing và Sales.
* Mẫu nội dung.
* Sales script.
* Dashboard definition.
* Tài liệu đào tạo và chuyển giao.

**Không lưu thông tin khách hàng thật, số điện thoại, email, token hoặc mật khẩu trong Git.**

---

## 4.2. CRM tôi đề xuất

### Lựa chọn chính: Twenty CRM

Twenty phù hợp với định hướng của bạn vì:

* Có thể self-host.
* Có objects, views, workflows và agents.
* Có thể mở rộng cấu trúc dữ liệu bằng code.
* Dùng TypeScript, NestJS, PostgreSQL và Redis.
* Phù hợp để sau này đóng gói thành giải pháp cho công ty khác. ([GitHub][1])

Twenty yêu cầu tối thiểu khoảng 2 GB RAM cho môi trường Docker Compose. Vì VPS Hermes hiện tại của bạn chỉ khoảng 4 GB RAM và đã chạy nhiều Agent, tôi không khuyến nghị cài Twenty chung trên VPS Hermes. Nên dùng VPS riêng tối thiểu 4 GB RAM; 8 GB nếu chạy thêm automation và analytics. ([Twenty Documentation][2])

Lưu ý: phần lớn Twenty dùng AGPLv3, nhưng một số file Enterprise có giấy phép thương mại riêng. Khi đóng gói bán hoặc triển khai cho khách hàng, NguyenLinh phải kiểm tra phạm vi giấy phép trước khi tùy biến và phân phối. ([GitHub][3])

### Phương án nhẹ hơn: EspoCRM

EspoCRM đã có sẵn lead, contact, opportunity, campaign, support case và REST API. Hệ thống chạy trên PHP và hỗ trợ MySQL, MariaDB hoặc PostgreSQL; giấy phép AGPLv3. Đây là phương án phù hợp nếu ưu tiên ổn định, nhẹ và triển khai nhanh hơn. ([GitHub][4])

### Kết luận

* **Chiến lược dài hạn, AI-first, sản phẩm hóa:** Twenty CRM.
* **Cần chạy nhanh, tài nguyên thấp:** EspoCRM.
* **Tôi nghiêng về Twenty CRM trên VPS riêng.**

---

## 4.3. Repo nội bộ cần tạo

Tên đề xuất:

```text
hung-aai-growth-os
```

Cấu trúc:

```text
hung-aai-growth-os/
├── README.md
├── GOVERNANCE.md
├── CHANGELOG.md
│
├── docs/
│   ├── vision/
│   ├── architecture/
│   ├── customer-journeys/
│   └── glossary/
│
├── crm/
│   ├── schema/
│   ├── pipelines/
│   ├── lead-scoring/
│   ├── field-definitions/
│   └── sample-data/
│
├── marketing/
│   ├── brand/
│   ├── personas/
│   ├── offers/
│   ├── funnels/
│   ├── campaigns/
│   ├── content-pillars/
│   └── content-calendar/
│
├── sales/
│   ├── qualification/
│   ├── scripts/
│   ├── objection-handling/
│   ├── follow-up/
│   ├── proposals/
│   └── closing-checklists/
│
├── customer-success/
│   ├── onboarding/
│   ├── retention/
│   ├── renewal/
│   └── referral/
│
├── automations/
│   ├── n8n/
│   ├── crm-workflows/
│   ├── notifications/
│   └── email-sequences/
│
├── analytics/
│   ├── kpi-definitions/
│   ├── dashboards/
│   ├── attribution/
│   └── weekly-reports/
│
├── agents/
│   ├── LinhAn/
│   ├── TuanHa/
│   ├── ContentOps/
│   ├── SalesOps/
│   └── CustomerSuccess/
│
├── infrastructure/
│   ├── crm/
│   ├── docker/
│   ├── backup/
│   └── monitoring/
│
└── templates/
    ├── campaign-brief.md
    ├── content-brief.md
    ├── sales-call-review.md
    └── weekly-growth-report.md
```

### Nguyên tắc repo

* `main`: phiên bản production.
* Mọi thay đổi CRM, workflow và SOP phải có pull request.
* Secrets chỉ lưu trong `.env`, secret manager hoặc VPS.
* Backup database tách khỏi Git.
* Mỗi chiến dịch có campaign ID.
* Mỗi workflow phải có owner, phiên bản, log lỗi và rollback.
* Không sửa trực tiếp mã nguồn upstream của CRM nếu chưa cần thiết.

---

# 5. Thiết kế dữ liệu CRM

## 5.1. Các đối tượng chính

| Đối tượng    | Nội dung                                       |
| ------------ | ---------------------------------------------- |
| Contact      | Cá nhân, trader, học viên, khách hàng          |
| Company      | Công ty, đối tác, khách hàng B2B               |
| Lead         | Người mới để lại thông tin                     |
| Opportunity  | Cơ hội bán hàng cụ thể                         |
| Product      | Khóa học, bot, membership, dịch vụ             |
| Campaign     | Chiến dịch tạo ra lead                         |
| Touchpoint   | Bài viết, email, video, cuộc gọi, tin nhắn     |
| Order        | Giao dịch đã phát sinh                         |
| Subscription | Membership hoặc dịch vụ định kỳ                |
| Support Case | Yêu cầu hỗ trợ                                 |
| Consent      | Đồng ý nhận email, tin nhắn và sử dụng dữ liệu |

## 5.2. Trường bắt buộc

Mỗi lead tối thiểu phải có:

```text
- Họ tên
- Email hoặc số điện thoại
- Nguồn lead
- Campaign ID
- UTM source
- UTM medium
- UTM campaign
- Persona
- Sản phẩm quan tâm
- Mức độ quan tâm
- Owner
- Trạng thái
- Next action
- Next action date
- First touch
- Last touch
- Lý do Won/Lost
```

---

# 6. Pipeline Marketing – Sales

```text
Visitor
  ↓
Subscriber
  ↓
Lead
  ↓
MQL – Marketing Qualified Lead
  ↓
SQL – Sales Qualified Lead
  ↓
Discovery/Consultation
  ↓
Proposal
  ↓
Negotiation/Follow-up
  ↓
Won / Lost
  ↓
Onboarding
  ↓
Active Customer
  ↓
Renewal / Upsell / Referral
```

## Trạng thái CRM đề xuất

| Stage            | Điều kiện chuyển bước                     |
| ---------------- | ----------------------------------------- |
| New Lead         | Đã có thông tin liên hệ                   |
| Contacted        | Đã gửi phản hồi hoặc liên hệ              |
| Engaged          | Lead đã phản hồi hoặc thực hiện hành động |
| MQL              | Phù hợp persona và có nhu cầu             |
| SQL              | Nhu cầu rõ, có khả năng mua               |
| Discovery Booked | Đã đặt lịch                               |
| Proposal Sent    | Đã gửi phương án hoặc báo giá             |
| Follow-up        | Đang xử lý phản đối hoặc chờ quyết định   |
| Won              | Đã thanh toán                             |
| Lost             | Không mua, phải ghi lý do                 |
| Nurture          | Chưa sẵn sàng, tiếp tục nuôi dưỡng        |
| Referral         | Khách hàng có khả năng giới thiệu         |

### Quy tắc cứng

* Không có lead nào nằm ngoài CRM.
* Mỗi opportunity phải có `next_action` và `next_action_date`.
* Opportunity quá ba ngày không hoạt động phải cảnh báo.
* Lost bắt buộc có lý do.
* Không xóa lead, chỉ thay đổi trạng thái.
* Lead trùng phải được merge.

---

# 7. Lead scoring ban đầu

Dùng thang điểm 100:

| Nhóm                         | Điểm |
| ---------------------------- | ---: |
| Phù hợp chân dung khách hàng |   40 |
| Mức độ có nhu cầu/mua hàng   |   40 |
| Tương tác nội dung           |   20 |

Ví dụ:

* Đúng persona trader kỹ thuật: +15.
* Đang dùng MT4/MT5: +10.
* Có nhu cầu làm bot: +15.
* Đăng ký tư vấn: +25.
* Hỏi giá hoặc lộ trình: +15.
* Xem webinar: +10.
* Chỉ tải tài liệu nhưng không tương tác: +5.

Ngưỡng thử nghiệm:

* MQL: từ 50 điểm.
* SQL: từ 70 điểm và có nhu cầu cụ thể.
* Sau 30 ngày phải hiệu chỉnh theo dữ liệu thực tế.

---

# 8. Hệ thống sản phẩm và offer

## Tầng 1 — Thu hút miễn phí

* Checklist lập trình EA.
* Checklist kiểm tra hệ thống Auto Trade.
* Bộ câu hỏi biến phương pháp trade thành rule.
* Checklist quản trị rủi ro FTMO.
* Webinar Auto & AI Trading.
* Báo cáo hoặc case study thực chiến.

## Tầng 2 — Sản phẩm nhập môn

* Workshop ngắn.
* Template MQL5.
* Bộ indicator/tool.
* Mini-course.
* Audit EA hoặc audit chiến lược.

## Tầng 3 — Sản phẩm cốt lõi

* Auto & AI Trade Mastery.
* Khóa MQL5.
* Membership Skool.
* Chương trình xây hệ thống giao dịch.
* Chương trình FTMO có kỷ luật và quản trị rủi ro.

## Tầng 4 — Premium

* Coach 1:1 Trade tay thành EA.
* Lập trình EA theo yêu cầu.
* Tối ưu hệ thống Auto Trading.
* Xây AI Agent cho trader.
* Tư vấn triển khai hệ thống cho đội nhóm.

## Tầng 5 — B2B

* Xây phòng AI Agent cho doanh nghiệp.
* Đào tạo Marketing–Sales Automation.
* Chuyển giao Growth Operating System.
* Xây hệ thống CRM, automation và Agent nội bộ cho SME/OPC.

Phòng Marketing–Sales này phải trở thành **case study đầu tiên cho sản phẩm B2B của bạn**.

---

# 9. Kênh Marketing online ưu tiên

## Nhóm 1 — Kênh sở hữu

1. Website chính.
2. Blog/SEO.
3. Email list.
4. Skool.
5. Telegram.
6. Zalo OA hoặc Zalo cá nhân theo quy trình.
7. CRM database.

Đây là tài sản dài hạn vì không phụ thuộc hoàn toàn vào thuật toán mạng xã hội.

## Nhóm 2 — Kênh tạo nhận diện

| Kênh             | Vai trò                                   |
| ---------------- | ----------------------------------------- |
| Facebook cá nhân | Xây niềm tin và thương hiệu Hùng AAI      |
| Fanpage          | Nội dung hệ thống, quảng cáo, retargeting |
| Facebook Group   | Nuôi cộng đồng và thảo luận               |
| YouTube          | Nội dung chuyên sâu và tìm kiếm dài hạn   |
| TikTok           | Mở rộng độ phủ                            |
| Reels/Shorts     | Tái sử dụng video ngắn                    |
| LinkedIn         | B2B, AI Agent, đào tạo doanh nghiệp       |

## Nhóm 3 — Paid media

Chỉ chạy khi đã có:

* Landing page.
* Pixel và conversion tracking.
* CRM.
* Quy trình follow-up.
* Offer đã được kiểm chứng.
* Dashboard đo CPL, CAC và doanh thu.

Thứ tự thử nghiệm:

1. Meta retargeting.
2. Meta lead generation.
3. Google Search cho nhu cầu rõ.
4. YouTube retargeting.
5. TikTok Ads khi có đủ nội dung video tốt.

## Nhóm 4 — Partnership

* Đối tác broker, VPS, công cụ trading.
* Giảng viên và cộng đồng trading.
* Cộng đồng lập trình.
* Trung tâm đào tạo.
* SME có nhu cầu AI automation.
* Affiliate/referral từ học viên cũ.

---

# 10. Content Engine

## Sáu trụ cột nội dung

1. **Auto Trading thực chiến.**
2. **Lập trình MQL4/MQL5.**
3. **AI Agent cho trader và doanh nghiệp.**
4. **Phương pháp trade và quản trị rủi ro.**
5. **Case study học viên, EA và hệ thống.**
6. **Tư duy hệ thống, kỷ luật và tỉnh thức.**

## Quy trình một nội dung gốc

```text
1 video dài hoặc livestream
        ↓
3–5 video ngắn
        ↓
2–3 bài Facebook
        ↓
1 bài blog
        ↓
1 email
        ↓
1 infographic/checklist
        ↓
FAQ cho Sales Agent
```

## Nhịp vận hành đề xuất mỗi tuần

* 1 nội dung chuyên sâu.
* 3–5 video ngắn.
* 3 bài Facebook.
* 1 email.
* 1 case study hoặc nội dung chứng minh năng lực.
* 1 buổi livestream, webinar hoặc hỏi đáp mỗi hai tuần.

Ưu tiên chất lượng và khả năng chuyển đổi hơn số lượng bài đăng.

---

# 11. Automation cần triển khai

n8n phù hợp làm lớp kết nối giữa website, CRM, Telegram, email và các Agent. Tài liệu chính thức khuyến nghị Docker cho phần lớn trường hợp self-host và có Community Edition cho self-hosting. ([n8n Docs][5])

## Sáu workflow bắt buộc

### Workflow 1: Lead Capture

```text
Form/Inbox/Webinar
→ kiểm tra dữ liệu
→ chống trùng
→ tạo Contact/Lead trong CRM
→ ghi nguồn và UTM
→ gán owner
→ gửi xác nhận
→ báo Sales Agent
```

### Workflow 2: Speed-to-lead

```text
Lead mới
→ phản hồi tự động ngay
→ tạo task cho Sales
→ chưa xử lý sau 2 giờ
→ cảnh báo LinhAn
```

### Workflow 3: Booking

```text
Lead đặt lịch
→ cập nhật CRM
→ gửi xác nhận
→ nhắc trước lịch
→ sau cuộc gọi yêu cầu ghi kết quả
```

### Workflow 4: Follow-up

```text
Không phản hồi
→ follow-up theo chuỗi
→ có phản hồi thì dừng chuỗi
→ hết chuỗi chuyển Nurture
```

### Workflow 5: Won → Onboarding

```text
Thanh toán
→ Opportunity = Won
→ tạo Order
→ cấp quyền sản phẩm
→ gửi onboarding
→ giao Customer Success
```

### Workflow 6: Lost/Nurture

```text
Lost
→ ghi lý do
→ phân nhóm
→ đưa vào nội dung nuôi dưỡng phù hợp
→ đánh giá lại sau 30/60/90 ngày
```

---

# 12. Công cụ bổ sung theo từng giai đoạn

## Giai đoạn đầu

* Twenty hoặc EspoCRM.
* n8n.
* Website/landing page.
* Google Analytics/Search Console.
* Meta Pixel.
* CRM dashboard.
* Email gửi giao dịch và nurture cơ bản.

## Giai đoạn mở rộng

### Chatwoot

Chatwoot có thể gom website chat, email, Facebook, Instagram, WhatsApp, Telegram và nhiều kênh vào một inbox. Tuy nhiên cấu hình self-host chính thức yêu cầu tối thiểu khoảng 4 GB RAM, nên không cài chung VPS Hermes hiện tại. ([GitHub][6])

### Mautic

Mautic phù hợp khi database lớn và cần segmentation, campaign builder, email nurture đa bước và marketing automation chuyên sâu. Không cần triển khai ngay trong giai đoạn MVP. ([GitHub][7])

---

# 13. KPI của phòng Marketing–Sales

## North Star Metric

> **Doanh thu thực thu từ đúng nhóm khách hàng mục tiêu.**

Không dùng follower, lượt xem hoặc số bài đăng làm chỉ số chính.

## Marketing KPI

* Số lead theo nguồn.
* Cost per lead.
* Tỷ lệ landing page.
* MQL rate.
* Chi phí trên MQL.
* Tỷ lệ lead có nguồn đầy đủ.
* Tỷ lệ nội dung tạo ra lead.
* Organic traffic.
* Email open/click/reply.

## Sales KPI

* Speed-to-lead.
* Contact rate.
* MQL → SQL.
* SQL → Booking.
* Show-up rate.
* Booking → Proposal.
* Proposal → Won.
* Close rate.
* Sales cycle.
* Average order value.
* Doanh thu thực thu.
* Lý do Lost.

## Customer Success KPI

* Activation rate.
* Tỷ lệ hoàn thành onboarding.
* Retention.
* Renewal.
* Upsell.
* Referral.
* CSAT/NPS.
* Thời gian xử lý yêu cầu.

## Data KPI

* 100% lead nằm trong CRM.
* Trên 95% lead xác định được nguồn.
* Trên 90% opportunity có next action.
* Tỷ lệ trùng dữ liệu dưới 2%.
* Không để lead mới quá hai giờ làm việc chưa được xử lý.

Các ngưỡng chuyển đổi và CAC phải được đặt sau khi có dữ liệu nền 30 ngày.

---

# 14. Quyền hạn và hàng rào an toàn

## Agent được phép

* Nghiên cứu.
* Soạn nội dung.
* Tạo campaign brief.
* Cập nhật CRM.
* Chấm điểm lead.
* Soạn câu trả lời.
* Tạo task follow-up.
* Phân tích dữ liệu.
* Đề xuất thử nghiệm.

## Phải được bạn phê duyệt

* Giá bán.
* Mức giảm giá.
* Ngân sách quảng cáo.
* Nội dung cam kết kết quả.
* Chính sách hoàn tiền.
* Gửi email hàng loạt.
* Đăng nội dung nhạy cảm.
* Thay đổi offer.
* Ký kết hợp tác.
* Báo giá B2B.
* Công bố hiệu suất giao dịch.

Đặc biệt trong lĩnh vực trading:

* Không cam kết lợi nhuận.
* Không dùng kết quả quá khứ để bảo đảm tương lai.
* Phải có disclaimer.
* Không tự động nhắn tin spam.
* Phải lưu consent và hỗ trợ unsubscribe.
* Phân quyền truy cập dữ liệu khách hàng theo vai trò.

---

# 15. Lộ trình triển khai 90 ngày

| Giai đoạn           |   Thời gian | Kết quả bắt buộc                                                     |
| ------------------- | ----------: | -------------------------------------------------------------------- |
| GĐ0: Audit          |    Ngày 1–7 | Kiểm kê sản phẩm, kênh, data, nội dung, khách hàng và funnel hiện có |
| GĐ1: Foundation     |   Ngày 8–21 | Repo, CRM, data model, pipeline, phân quyền, backup                  |
| GĐ2: Funnel MVP     |  Ngày 22–45 | Landing page, lead magnet, form, UTM, lead scoring, follow-up        |
| GĐ3: Growth Engine  |  Ngày 46–70 | Content engine, webinar, email nurture, sales scripts, onboarding    |
| GĐ4: Optimization   |  Ngày 71–90 | Dashboard, A/B test, retargeting, referral, review doanh thu         |
| GĐ5: Productization | Sau ngày 90 | Đóng gói SOP để chuyển giao cho SME/OPC                              |

---

# 16. Kanban Epic giao cho LinhAn

```text
EPIC-MKS-00 — Audit hiện trạng
EPIC-MKS-01 — Thiết kế phòng Growth & Revenue
EPIC-MKS-02 — Tạo repo hung-aai-growth-os
EPIC-MKS-03 — Lựa chọn và triển khai CRM
EPIC-MKS-04 — Thiết kế CRM data model
EPIC-MKS-05 — Chuẩn hóa sản phẩm và offer
EPIC-MKS-06 — Xây ICP và customer journey
EPIC-MKS-07 — Xây funnel MVP
EPIC-MKS-08 — Content Engine
EPIC-MKS-09 — Sales Pipeline và Sales Playbook
EPIC-MKS-10 — Automation với n8n
EPIC-MKS-11 — Analytics và Dashboard
EPIC-MKS-12 — Customer Success
EPIC-MKS-13 — Compliance và Data Governance
EPIC-MKS-14 — Đóng gói bộ chuyển giao doanh nghiệp
```

---

# 17. Lệnh triển khai gửi trực tiếp cho LinhAn

```markdown
# MỆNH LỆNH XÂY PHÒNG MARKETING – SALES

## Người phụ trách

LinhAn — Head of Growth & Revenue Operations.

## Mục tiêu

Xây dựng phòng Marketing–Sales hoàn chỉnh cho hệ sinh thái
“Đinh Văn Hùng – Auto & AI Trade”.

Hệ thống phải quản lý đầy đủ hành trình:

Thị trường → Nội dung → Lead → CRM → Tư vấn → Bán hàng
→ Onboarding → Chăm sóc → Gia hạn → Giới thiệu.

Phòng này đồng thời phải được thiết kế thành một mô hình có thể
đóng gói và chuyển giao cho SME, OPC và các doanh nghiệp khác.

## Nhân sự sử dụng

- LinhAn: điều phối và quản trị toàn phòng.
- TuanHa: Growth Strategy, nghiên cứu thị trường, offer và funnel.
- NguyenLinh: CRM, website, landing page, tracking, API và n8n.
- Tạo thêm subagent ContentOps.
- Tạo thêm subagent SalesCRM.
- Chưa tạo Ads Agent cho đến khi funnel và tracking hoạt động.

## Giai đoạn 0 — Audit bắt buộc

1. Kiểm kê toàn bộ sản phẩm và dịch vụ hiện có.
2. Kiểm kê website, Fanpage, Facebook, YouTube, TikTok, Skool,
   Telegram, Zalo, email list và cộng đồng.
3. Kiểm kê dữ liệu lead và khách hàng hiện có.
4. Kiểm kê nội dung, tài liệu, video và lead magnet.
5. Xác định các persona hiện tại.
6. Vẽ customer journey hiện tại.
7. Xác định các điểm thất thoát lead và doanh thu.
8. Không cài CRM trước khi hoàn thành báo cáo audit.

## Giai đoạn 1 — Repo và CRM

1. Tạo private repo `hung-aai-growth-os`.
2. Tạo cấu trúc thư mục theo kiến trúc Growth OS.
3. So sánh Twenty CRM và EspoCRM.
4. Ưu tiên Twenty CRM trên VPS riêng.
5. Không cài CRM chung VPS Hermes hiện tại nếu chưa audit tài nguyên.
6. Thiết kế data model, pipeline và phân quyền.
7. Không lưu dữ liệu khách hàng hoặc secrets trong Git.
8. Thiết lập backup và recovery test.

## Giai đoạn 2 — Funnel MVP

1. Chọn một sản phẩm cốt lõi để thử nghiệm.
2. Xây một lead magnet.
3. Xây một landing page.
4. Kết nối form → n8n → CRM.
5. Gắn đầy đủ UTM.
6. Xây lead scoring.
7. Xây follow-up workflow.
8. Xây booking và reminder workflow.
9. Xây Sales Playbook và objection handling.

## Giai đoạn 3 — Content và Sales Engine

1. Chuẩn hóa sáu content pillars.
2. Xây lịch nội dung 30 ngày.
3. Thiết kế quy trình tái sử dụng nội dung.
4. Xây email nurture.
5. Xây kịch bản tư vấn.
6. Xây quy trình Won, Lost và Nurture.
7. Xây onboarding và Customer Success.

## KPI bắt buộc

- 100% lead được đưa vào CRM.
- Trên 95% lead có nguồn rõ ràng.
- Trên 90% opportunity có next action.
- Lead mới được phản hồi tự động ngay.
- Lead chưa được con người xử lý sau hai giờ làm việc phải cảnh báo.
- Mọi Lost opportunity phải có lý do.
- Báo cáo tuần phải thể hiện pipeline và doanh thu thực thu.

## Hàng rào quyền hạn

Agent không được tự ý:

- Thay đổi giá.
- Giảm giá.
- Chạy quảng cáo.
- Gửi email hàng loạt.
- Cam kết lợi nhuận.
- Công bố kết quả trading.
- Ký hợp tác.
- Xóa dữ liệu khách hàng.
- Xuất dữ liệu khách hàng ra ngoài hệ thống.

Các hành động trên phải được anh Hùng phê duyệt.

## Cơ chế báo cáo

Báo cáo Giai đoạn 0 phải gồm:

1. Executive Summary.
2. Asset Inventory.
3. Product and Offer Map.
4. Channel Audit.
5. Customer Data Audit.
6. Funnel Audit.
7. Skill Gap.
8. Tool Gap.
9. Risk Register.
10. Kiến trúc đề xuất.
11. Kanban backlog.
12. Kế hoạch triển khai 90 ngày.

Chỉ chuyển sang Giai đoạn 1 sau khi báo cáo Audit đã hoàn thành.
```

## Chốt cuối cùng

Thứ tự đúng là:

1. **Audit hiện trạng.**
2. Chuẩn hóa sản phẩm và khách hàng.
3. Tạo repo Growth OS.
4. Cài CRM trên hạ tầng riêng.
5. Xây một funnel MVP.
6. Đưa toàn bộ lead vào CRM.
7. Chuẩn hóa Sales Playbook.
8. Tạo content engine.
9. Sau khi có dữ liệu mới chạy quảng cáo.
10. Đóng gói hệ thống thành sản phẩm chuyển giao doanh nghiệp.

Điểm mấu chốt: **CRM không cứu được một offer yếu, quảng cáo không cứu được một funnel hỏng, và Agent không cứu được một quy trình chưa được định nghĩa.**

[1]: https://github.com/twentyhq/twenty "GitHub - twentyhq/twenty: The open alternative to Salesforce, designed for AI. · GitHub"
[2]: https://docs.twenty.com/developers/self-host/capabilities/docker-compose?utm_source=chatgpt.com "Docker Compose - Twenty Documentation"
[3]: https://github.com/twentyhq/twenty/blob/main/LICENSE "twenty/LICENSE at main · twentyhq/twenty · GitHub"
[4]: https://github.com/espocrm/espocrm "GitHub - espocrm/espocrm: EspoCRM – Open Source CRM Application · GitHub"
[5]: https://docs.n8n.io/hosting/installation/docker/?utm_source=chatgpt.com "Docker | n8n Docs"
[6]: https://github.com/chatwoot/chatwoot "GitHub - chatwoot/chatwoot: Open-source live-chat, email support, omni-channel desk. An alternative to Intercom, Zendesk, Salesforce Service Cloud etc.  · GitHub"
[7]: https://github.com/mautic/mautic "GitHub - mautic/mautic: Mautic: Open Source Marketing Automation Software. · GitHub"
