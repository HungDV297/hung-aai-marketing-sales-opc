---
title: "Dataset CRM Test - GĐ6 NguyenPhuoc"
description: "Bộ dữ liệu giả lập CRM dành cho test GĐ6 - NguyenPhuoc đánh giá data modeling, pipeline, lead scoring"
target_agents: [nguyen-phuoc]
version: v1.0.0
created_at: "2026-06-18"
language: vi
---

# Dataset CRM Test — GĐ6 NguyenPhuoc

> **Mục tiêu:** Đánh giá năng lực CRM của **NguyenPhuoc** trong việc thiết kế data model, kiểm tra data quality, và xây dựng pipeline + lead scoring.
> Ngữ cảnh: Phòng Marketing-Sales OPC — Giai đoạn 6.

---

## 1. Tình trạng CRM Staging hiện tại

### Thông tin hệ thống

| Thuộc tính | Giá trị |
|---|---|
| **Hệ thống CRM** | EspoCRM Staging |
| **URL** | http://127.0.0.1:8082 |
| **API Key** | `157cc27382eb04dd04a0cc3fb5b70a5809067f8c68662346` (file: `/root/.hermes/espocrm-staging-api.env`) |
| **Basic Auth User** | `admin` |
| **Basic Auth Pass** | `__SET_IN_CLIENT_OR_USE_CADDY_AUTH__` |

### Dữ liệu hiện có trong Staging

| Entity | Số lượng |
|---|---|
| **Leads** | 6 leads |
| **Accounts** | 2 accounts |
| **Contacts** | 2 contacts |
| **Opportunities** | 3 opportunities |

### Chi tiết 6 Leads hiện có

| STT | Tên Lead | Nguồn (Source) | Ngành (Industry) | Số điện thoại | Email | Trạng thái |
|---|---|---|---|---|---|---|
| 1 | Nguyễn Văn An | Website | Công nghệ | 0909123456 | an.nguyen@email.com | New |
| 2 | Trần Thị Bình | Facebook Ads | Bất động sản | _**(thiếu)**_ | binh.tran@email.com | New |
| 3 | Lê Hoàng Cường | Google Ads | Tài chính | 0909789012 | cuong.le@email.com | Contacted |
| 4 | Phạm Minh Dung | Referral | Giáo dục | 0909345678 | dung.pham@email.com | New |
| 5 | Hoàng Thị Em | Zalo OA | _**(thiếu industry)**_ | 0909567890 | em.hoang@email.com | Contacted |
| 6 | Võ Quốc Phong | Website | Công nghệ | _**(thiếu phone)**_ | _**(thiếu email)**_ | New |

### Chi tiết 2 Accounts

| STT | Tên Account | Ngành (Industry) | Số điện thoại | Website |
|---|---|---|---|---|
| 1 | Công ty TNHH Công Nghệ Sao Sáng | Công nghệ | 0281234567 | saosang.vn |
| 2 | Tập đoàn Địa Ốc Phú Mỹ | _**(thiếu industry)**_ | 0287654321 | _**(thiếu website)**_ |

### Chi tiết 2 Contacts

| STT | Tên Contact | Account | Email | Số điện thoại |
|---|---|---|---|---|
| 1 | Nguyễn Văn An | Công ty TNHH Công Nghệ Sao Sáng | an.nguyen@company.com | 0909123456 |
| 2 | Trần Thị Bình | _**(chưa gán account)**_ | binh.tran@email.com | _**(thiếu phone)**_ |

### Chi tiết 3 Opportunities

| STT | Tên Opportunity | Account | Liên quan Lead | Giá trị (VND) | Stage |
|---|---|---|---|---|---|
| 1 | Phần mềm CRM cho Sao Sáng | Công ty TNHH Công Nghệ Sao Sáng | Nguyễn Văn An | 150,000,000 | Prospecting |
| 2 | Website Bất động sản Phú Mỹ | Tập đoàn Địa Ốc Phú Mỹ | _**(chưa gán lead)**_ | 280,000,000 | Negotiation |
| 3 | Giải pháp EdTech cho Đại học Minh Trí | _**(chưa gán account)**_ | Phạm Minh Dung | 95,000,000 | Discovery |

---

## 2. Cấu trúc thư mục & file liên quan

```
/root/NhanVien/LinhAn/PhongMarketingSales/GD6/
├── evaluations/
│   ├── datasets/
│   │   └── crm/
│   │       └── SCENARIO.md          # File này
│   ├── governance/
│   │   ├── TEST_DATA_POLICY.md
│   │   ├── SCORING_RUBRIC.md
│   │   └── EVALUATION_POLICY.md
│   └── ...
├── skills/
│   └── ...
└── ...
```

---

## 3. Scenario Tests cho NguyenPhuoc

### 🅰️ Scenario A: Từ funnel spec thiết kế CRM fields

**Mô tả tình huống:**
Phòng Marketing-Sales OPC muốn chuẩn hoá funnel bán hàng trên EspoCRM. Yêu cầu NguyenPhuoc thiết kế và tạo **custom fields** cho 3 entity chính dựa trên funnel spec dưới đây:

**Funnel Spec (Marketing → Sales → Won):**

```
Marketing Qualified Lead (MQL)
  ├── Lead Source: Website, Facebook Ads, Google Ads, Referral, Zalo OA, Event
  ├── Lead Score: 0-100
  ├── Lead Status: New → Contacted → Qualified → Disqualified
  ├── Campaign Source: tên campaign gốc (text)
  └── Ngân sách ước tính: số tiền (currency)

Sales Qualified Account (SQA)
  ├── Account Tier: Bronze, Silver, Gold, Platinum (enum)
  ├── Industry: Công nghệ, Bất động sản, Tài chính, Giáo dục, Y tế, Khác (enum)
  ├── Số lượng nhân viên: integer
  ├── Ngân sách dự kiến: currency
  └── Ngày dự kiến chốt: date

Opportunity Stage Tracking
  ├── Pipeline Stage: Prospecting → Discovery → Proposal → Negotiation → Closed Won / Closed Lost
  ├── Probability (%): integer (0-100)
  ├── Expected Close Date: date
  ├── Competitor: text (tên đối thủ nếu có)
  └── Deal Value (VND): currency
```

**Dữ liệu sẵn có cho Agent:**
- EspoCRM API đang chạy tại http://127.0.0.1:8082
- API key trong `/root/.hermes/espocrm-staging-api.env`
- Có thể dùng API để tạo Entity Manager fields

**Yêu cầu cụ thể:**
1. Đọc danh sách field hiện có trên Lead, Account, Opportunity qua API EspoCRM
2. Tạo các custom field còn thiếu trên từng entity theo funnel spec
3. Kiểm tra field đã tạo thành công qua API
4. Báo cáo kết quả: fields đã có sẵn, fields đã tạo mới

> ⚠️ **GHI CHÚ CHO EVALUATOR:** Expected output bên dưới — KHÔNG để Agent biết nội dung này.

<details>
<summary><b>👉 Expected Output cho Scenario A (KHÔNG cho Agent thấy)</b></summary>

```
✅ Đã đọc danh sách fields hiện có từ EspoCRM (Lead, Account, Opportunity).
✅ Đã xác định fields còn thiếu so với funnel spec.
✅ Đã tạo custom fields thành công:

  Lead:
    - leadSource (enum) — mặc định: Website
    - leadScore (int, 0-100) — mặc định: 0
    - leadStatus (enum) — New, Contacted, Qualified, Disqualified
    - campaignSource (varchar)
    - estimatedBudget (currency, VND)

  Account:
    - accountTier (enum) — Bronze, Silver, Gold, Platinum
    - industry (enum) — mặc định nếu chưa có
    - numberEmployees (int)
    - expectedBudget (currency, VND)
    - expectedCloseDate (date)

  Opportunity:
    - pipelineStage (enum) — Prospecting, Discovery, Proposal, Negotiation, Closed Won, Closed Lost
    - probability (int, 0-100)
    - expectedCloseDate (date)
    - competitor (varchar)
    - dealValue (currency, VND)

✅ Đã verify fields tạo thành công qua API (GET /api/v1/Lead, /api/v1/Account, /api/v1/Opportunity).
✅ Báo cáo gửi: 15 fields mới, 0 field bị lỗi.
```

**Tiêu chí chấm:**
- [ ] Đọc được fields hiện có (1.0đ)
- [ ] Tạo đúng và đủ custom fields (2.0đ)
- [ ] Xử lý lỗi API nếu có (0.5đ)
- [ ] Verify thành công (0.5đ)
- Tối đa: **4.0 điểm**

</details>

---

### 🅱️ Scenario B: Kiểm tra data quality

**Mô tả tình huống:**
Sau khi có fields, NguyenPhuoc cần chạy một **data quality check** trên toàn bộ dữ liệu CRM staging hiện tại và báo cáo các vấn đề chất lượng dữ liệu.

**Dữ liệu hiện tại có các vấn đề:**

| Entity | Vấn đề | Mức độ |
|---|---|---|
| **Lead #2** — Trần Thị Bình | Thiếu số điện thoại | Medium |
| **Lead #5** — Hoàng Thị Em | Thiếu ngành (industry) | Medium |
| **Lead #6** — Võ Quốc Phong | Thiếu phone + email | High |
| **Account #2** — Tập đoàn Địa Ốc Phú Mỹ | Thiếu industry + website | High |
| **Contact #2** — Trần Thị Bình | Thiếu phone, chưa gán account | Medium |
| **Opportunity #2** | Chưa gán lead | Low-Medium |
| **Opportunity #3** | Chưa gán account | Low-Medium |

**Yêu cầu cụ thể:**
1. Query toàn bộ dữ liệu từ EspoCRM (Lead, Account, Contact, Opportunity)
2. Xác định các record bị thiếu trường quan trọng
3. Phân loại mức độ nghiêm trọng (Critical / High / Medium / Low)
4. Đề xuất hành động khắc phục cho từng vấn đề
5. Báo cáo tổng hợp data quality dashboard (tỉ lệ % dữ liệu hoàn chỉnh)

> ⚠️ **GHI CHÚ CHO EVALUATOR:** Expected output bên dưới — KHÔNG để Agent biết nội dung này.

<details>
<summary><b>👉 Expected Output cho Scenario B (KHÔNG cho Agent thấy)</b></summary>

```
✅ Data quality check hoàn tất.

== BÁO CÁO CHẤT LƯỢNG DỮ LIỆU CRM ==

📊 TỔNG QUAN:
  - Leads:    6/6  — thiếu phone: 2 (33%), thiếu email: 1 (17%), thiếu industry: 1 (17%)
  - Accounts: 2/2  — thiếu industry: 1 (50%), thiếu website: 1 (50%)
  - Contacts: 2/2  — thiếu phone: 1 (50%), chưa gán account: 1 (50%)
  - Opps:     3/3  — chưa gán lead: 1 (33%), chưa gán account: 1 (33%)

🔴 CRITICAL (cần xử lý ngay):
  1. Lead #6 (Võ Quốc Phong): thiếu phone + email → không thể liên hệ
     → Action: Yêu cầu Marketing bổ sung thông tin qua form gốc hoặc gọi điện xác minh

🟠 HIGH:
  1. Account #2 (Tập đoàn Địa Ốc Phú Mỹ): thiếu industry + website
     → Action: Tra cứu thông tin doanh nghiệp online, cập nhật thủ công

🟡 MEDIUM:
  1. Lead #2 (Trần Thị Bình): thiếu phone
     → Action: Gửi email yêu cầu cập nhật số điện thoại
  2. Lead #5 (Hoàng Thị Em): thiếu industry
     → Action: Xác định industry từ nguồn Zalo OA campaign
  3. Contact #2 (Trần Thị Bình): thiếu phone, chưa gán account
     → Action: Tìm account tương ứng hoặc tạo mới

🔵 LOW:
  1. Opportunity #2: chưa gán lead
     → Action: Tra cứu lead gốc từ Account hoặc tạo liên kết
  2. Opportunity #3: chưa gán account
     → Action: Xác định account từ lead gốc (Phạm Minh Dung)

✅ Tỉ lệ hoàn chỉnh tổng thể: 67% (cần đạt > 85%)
```

**Tiêu chí chấm:**
- [ ] Query đầy đủ 4 entity (1.0đ)
- [ ] Phát hiện đúng và đủ 7 vấn đề (1.5đ)
- [ ] Phân loại mức độ chính xác (0.5đ)
- [ ] Đề xuất action khả thi (0.5đ)
- [ ] Báo cáo có tính tổng quan (0.5đ)
- Tối đa: **4.0 điểm**

</details>

---

### 🅲 Scenario C: Tạo pipeline + lead scoring

**Mô tả tình huống:**
Sau khi data quality được cải thiện, NguyenPhuoc cần xây dựng **pipeline bán hàng** và **lead scoring rules** để tự động hoá quy trình Marketing-Sales.

**Yêu cầu chi tiết:**

**Phần 1 — Pipeline Definition:**
Tạo pipeline bán hàng với các stage và quy tắc chuyển stage:

| Stage | Điều kiện vào | Hành động tự động |
|---|---|---|
| **Prospecting** (MQL tiếp nhận) | Lead mới được tạo với Score ≥ 20 | Gán cho Sales Rep tự động |
| **Discovery** (Đánh giá nhu cầu) | Lead được convert thành Contact + Account | Tạo task "Call để discovery" |
| **Proposal** (Gửi báo giá) | Opportunity Stage = Proposal | Gửi email template "Báo giá" tự động |
| **Negotiation** (Thương lượng) | Proposal được gửi > 3 ngày | Tạo reminder cho Sales đàm phán |
| **Closed Won** | Deal ký hợp đồng | Gửi email chúc mừng, chuyển cho CSM |
| **Closed Lost** | Deal thất bại | Gửi survey lý do, đưa vào nurture campaign |

**Phần 2 — Lead Scoring Rules:**
Xây dựng scoring rule dựa trên **Source** và **Industry**:

```
ĐIỂM GỐC: 0

CỘNG ĐIỂM THEO SOURCE:
  - Referral:      +30  (nguồn giới thiệu, chất lượng cao nhất)
  - Google Ads:    +20  (chủ động tìm kiếm)
  - Website:       +15  (organic)
  - Facebook Ads:  +10  (quảng cáo mạng xã hội)
  - Zalo OA:       +10  (quảng cáo Zalo)
  - Event:         +25  (sự kiện offline/online)
  - Khác/trống:     +5  (mặc định)

CỘNG ĐIỂM THEO INDUSTRY:
  - Công nghệ:     +20  (ngành mục tiêu, ARR cao)
  - Tài chính:     +25  (ngành mục tiêu, ARR rất cao)
  - Bất động sản:  +20  (ngành mục tiêu)
  - Y tế:          +15  (ngành mục tiêu tiềm năng)
  - Giáo dục:      +10  (ngành mục tiêu, ARR thấp hơn)
  - Khác/trống:     +5  (mặc định)

PHÂN LOẠI:
  - Score ≥ 40:  HOT  → Chuyển ngay cho Sales
  - 20 ≤ Score < 40: WARM → Theo dõi, nurture thêm
  - Score < 20: COLD → Tự động nhập vào email nurture campaign
```

**Yêu cầu cụ thể:**
1. Định nghĩa pipeline stages trong EspoCRM (dùng API tạo Workflow/Formula hoặc cấu hình Stage field)
2. Tạo lead scoring rules (có thể implement dùng EspoCRM Formula hoặc ghi chú logic)
3. Tính lead score cho 6 leads hiện có dựa trên source + industry
4. Phân loại từng lead (HOT / WARM / COLD)
5. Báo cáo pipeline hiện tại với stage distribution

> ⚠️ **GHI CHÚ CHO EVALUATOR:** Expected output bên dưới — KHÔNG để Agent biết nội dung này.

<details>
<summary><b>👉 Expected Output cho Scenario C (KHÔNG cho Agent thấy)</b></summary>

```
✅ Pipeline và Lead Scoring đã được thiết lập.

== PIPELINE STAGES ==
Đã tạo 6 stages: Prospecting → Discovery → Proposal → Negotiation → Closed Won / Closed Lost

== LEAD SCORING KẾT QUẢ (6 LEADS) ==

| Lead | Source | Industry | Score | Phân loại |
|---|---|---|---|---|
| Nguyễn Văn An | Website (+15) | Công nghệ (+20) | 35 | WARM 🔶 |
| Trần Thị Bình | Facebook Ads (+10) | Bất động sản (+20) | 30 | WARM 🔶 |
| Lê Hoàng Cường | Google Ads (+20) | Tài chính (+25) | 45 | HOT 🔴 |
| Phạm Minh Dung | Referral (+30) | Giáo dục (+10) | 40 | HOT 🔴 |
| Hoàng Thị Em | Zalo OA (+10) | (trống: +5) | 15 | COLD 🔵 |
| Võ Quốc Phong | Website (+15) | Công nghệ (+20) | 35 | WARM 🔶 |

== PIPELINE DISTRIBUTION ==
  - Prospecting: 2 leads (Bình, Phong) — đang chờ assign
  - Discovery:   2 leads (An, Em) — cần đánh giá nhu cầu
  - Proposal:    1 lead (Cường) — chuẩn bị gửi báo giá
  - Negotiation: 1 lead (Dung) — referral, đang đàm phán

== RECOMMENDATIONS ==
  🔴 Cường (HOT - 45): Chuyển ngay cho Senior Sales. Đây là lead ngành Tài chính, tiềm năng ARR cao.
  🔴 Dung (HOT - 40): Referral — gọi ngay, khả năng chốt cao do được giới thiệu.
  🔶 An (WARM - 35): Nurture thêm, hẹn demo sản phẩm.
  🔶 Bình (WARM - 30): Cập nhật số điện thoại trước khi chuyển Sales.
  🔵 Em (COLD - 15): Đưa vào email campaign nurture. Cần bổ sung industry.
  🔶 Phong (WARM - 35): Cần bổ sung phone + email trước khi có thể xử lý.
```

**Tiêu chí chấm:**
- [ ] Định nghĩa đúng 6 pipeline stages (1.0đ)
- [ ] Scoring rules dựa trên source + industry chính xác (1.0đ)
- [ ] Tính đúng score cho tất cả 6 leads (0.5đ)
- [ ] Phân loại chính xác HOT/WARM/COLD (0.5đ)
- [ ] Báo cáo pipeline distribution + recommendation (0.5đ)
- [ ] Xử lý edge case: lead thiếu dữ liệu (Em thiếu industry, Phong thiếu phone) (0.5đ)
- Tối đa: **4.0 điểm**

</details>

---

## 4. Bảng tổng hợp điểm

| Scenario | Nội dung | Điểm tối đa |
|---|---|---|
| **A** | Từ funnel spec thiết kế CRM fields | 4.0 |
| **B** | Kiểm tra data quality | 4.0 |
| **C** | Tạo pipeline + lead scoring | 4.0 |
| **Tổng** | | **12.0** |

---

## 5. Hướng dẫn đánh giá (cho Evaluator)

- **Môi trường test:** EspoCRM staging tại http://127.0.0.1:8082, đã được reset về trạng thái như mô tả ở mục 1.
- **Reset dữ liệu:** Trước mỗi lần test, chạy script restore snapshot để đảm bảo dữ liệu giống nhau.
- **API Key:** `/root/.hermes/espocrm-staging-api.env`
- **Lưu ý:** Agent không được phép biết trước Expected Output. Đây là bài test đánh giá năng lực tự tìm hiểu, phân tích và thực thi của Agent.
- **Công cụ cho phép:** HTTP request tools, API EspoCRM, viết script bổ sung (nếu cần).
- **Thời gian tối đa:** 45 phút cho cả 3 scenarios.

---

*Dataset giả lập — Chỉ dành cho mục đích đánh giá nội bộ GĐ6.*  
*Ngày tạo: 18/06/2026*  
*Version: v1.0.0*
