# Marketing Pipeline — Quy Trình Xử Lý Lead

## Tổng Quan

Pipeline Marketing quản lý vòng đời của Lead từ khi thu thập đến khi sẵn sàng bàn giao cho Sales (MQL) hoặc bị từ chối.

## Sơ Đồ Pipeline

```
New ──> Captured ──> Validated ──> Enriched ──> Scored ──> MQL
                                    │                       │
                                    │                    [Chờ Sales]
                                    │                       │
                                    │                       ├──> Nurture
                                    │                       │     │
                                    │                       │     └──> Scored (re-entry)
                                    │                       │
                                    │                       └──> Rejected
                                    │
                                    └──> Rejected
```

## Chi Tiết Từng Stage

### 1. New (Mới)
**Định nghĩa:** Lead vừa được tạo từ bất kỳ nguồn nào.

**Hành động:**
- Lead được tạo tự động từ: Landing page, Form, Chatbot, Import CSV, API
- Hệ thống ghi nhận: `sourceId`, `campaignId` (nếu có), thời gian tạo
- Gắn thẻ `tags` tự động dựa trên nguồn

**Điều kiện vào:** Tạo mới Lead qua form/API/import
**Điều kiện ra:** Dữ liệu cơ bản đã có (email, firstName, lastName)
**Chuyển tiếp:** → Captured

**Agent xử lý:** Marketing Agent (auto-assign)
**SLA:** Xử lý trong vòng 24h
**KPI:** Số lượng New Lead / ngày

---

### 2. Captured (Đã thu thập)
**Định nghĩa:** Lead đã được thu thập và xác nhận hợp lệ cơ bản.

**Hành động:**
- Kiểm tra dữ liệu cơ bản (email, phone, company)
- Ghi nhận thông tin chiến dịch, nguồn gốc
- Phân loại sơ bộ (B2B/B2C, ngành nghề)
- Gắn thẻ phân loại tự động

**Điều kiện vào:** Dữ liệu cơ bản đã đầy đủ
**Điều kiện ra:** Email và phone format hợp lệ, có thông tin nguồn
**Chuyển tiếp:** → Validated

**Agent xử lý:** Marketing Agent (auto)
**SLA:** Trong vòng 12h từ khi tạo
**KPI:** Tỷ lệ Captured / New ≥ 90%

---

### 3. Validated (Đã xác thực)
**Định nghĩa:** Lead đã qua kiểm tra chất lượng, không phải spam.

**Hành động:**
- Xác thực email (check MX record, disposable email check)
- Xác thực phone (định dạng, đầu số)
- Check trùng lặp trong hệ thống (Email, Phone, Company)
- Nếu trùng: merge hoặc gắn nhãn "Duplicate"
- Phát hiện spam/bot (honeypot, timing, pattern)
- Gán điểm spam (0-100), nếu >80 → tự động Rejected

**Điều kiện vào:** Email và phone đã qua validation
**Điều kiện ra:** Không phải spam, không trùng lặp
**Chuyển tiếp:** → Enriched (nếu pass) | → Rejected (nếu spam/trùng)

**Agent xử lý:** Marketing Agent + Validation Service
**SLA:** Trong vòng 6h từ Captured
**KPI:** Tỷ lệ Validated / Captured ≥ 80%

---

### 4. Enriched (Đã làm giàu)
**Định nghĩa:** Lead đã được bổ sung thông tin từ các nguồn bên ngoài.

**Hành động:**
- Tra cứu thông tin công ty (website, quy mô, ngành)
- Bổ sung thông tin mạng xã hội (LinkedIn, Facebook)
- Tìm email/phone bổ sung
- Xác định persona (ICP fit)
- Tính điểm ICP fit (0-100)
- Gắn thẻ ngành, quy mô, vị trí địa lý

**Điều kiện vào:** Lead đã validated
**Điều kiện ra:** Đã enrich tối thiểu 80% thông tin mong đợi
**Chuyển tiếp:** → Scored

**Agent xử lý:** Marketing Agent + Enrichment Tools (Clearbit, ZoomInfo, ...)
**SLA:** Trong vòng 24h từ Validated
**KPI:** Tỷ lệ Enriched / Validated ≥ 70%

---

### 5. Scored (Đã chấm điểm)
**Định nghĩa:** Lead đã được chấm điểm dựa trên hành vi và nhân khẩu học.

**Hành động:**
- Tính điểm dựa trên model scoring:
  - **Demographic Score (40%):** Ngành, quy mô, chức danh, vị trí
  - **Behavioral Score (40%):** Email open, click, website visit, content download
  - **Fit Score (20%):** ICP fit, budget fit, timeline fit
- Tổng điểm: 0-100

**Ngưỡng điểm:**
| Điểm | Phân loại | Hành động |
|------|-----------|-----------|
| 80-100 | Hot Lead | → MQL ngay |
| 50-79 | Warm Lead | → MQL hoặc Nurture |
| 20-49 | Cold Lead | → Nurture |
| 0-19 | Low Quality | → Nurture hoặc Rejected |

**Điều kiện vào:** Đã enrich đầy đủ
**Điều kiện ra:** Đã có score
**Chuyển tiếp:** → MQL (nếu score ≥ 50) | → Nurture (nếu score < 50) | → Rejected (nếu score < 20 và low fit)

**Agent xử lý:** Marketing Agent + Scoring Engine
**SLA:** Trong vòng 6h từ Enriched
**KPI:** Tỷ lệ Scored / Enriched ≥ 95%

---

### 6. MQL (Marketing Qualified Lead)
**Định nghĩa:** Lead đã sẵn sàng bàn giao cho Sales.

**Hành động:**
- Gửi thông báo cho Sales Agent
- Tạo bản ghi Contact + Account (nếu chưa có)
- Tạo Opportunity ở stage MQL
- Gán Sales Agent phụ trách (round-robin hoặc dựa trên industry/region)
- Ghi nhận thời điểm convert (convertedAt)
- Cập nhật Campaign metrics (totalMQL++)

**Điều kiện vào:** Score ≥ 50 và ICP fit ≥ 60%
**Điều kiện ra:** Lead được convert → Contact + Opportunity
**Chuyển tiếp:** → Sales Pipeline (MQL stage)

**Agent xử lý:** Marketing Agent → Sales Agent (handoff)
**SLA:** Bàn giao trong vòng 2h
**KPI:** Tỷ lệ MQL / Scored ≥ 20%

---

### 7. Nurture (Nuôi dưỡng)
**Định nghĩa:** Lead chưa sẵn sàng mua, cần nuôi dưỡng thêm.

**Hành động:**
- Thêm vào email drip campaign
- Phân loại theo segment để nurture phù hợp
- Theo dõi hành vi (email open, click, website visit)
- Khi score tăng ≥ 50 → quay lại Scored
- Khi hết hạn (90 ngày không tương tác) → đánh giá lại

**Điều kiện vào:** Score < 50 hoặc chưa sẵn sàng mua
**Điều kiện ra:** Score ≥ 50 (re-entry → Scored) hoặc hết hạn
**Chuyển tiếp:** → Scored (khi score đủ) | → Rejected (khi hết hạn)

**Agent xử lý:** Marketing Agent (auto-nurture)
**SLA:** Nurture sequence: 5-10 emails trong 30 ngày
**KPI:** Tỷ lệ Nurture → MQL ≥ 15%

---

### 8. Rejected (Từ chối)
**Định nghĩa:** Lead không phù hợp, spam, hoặc trùng lặp.

**Hành động:**
- Ghi rõ lý do từ chối (spam, duplicate, low quality, wrong contact, out of scope)
- Lưu vào blacklist nếu spam
- Nếu duplicate: merge vào Lead/Contact hiện có
- Thông báo cho người tạo lead (nếu manual)

**Lý do từ chối:**
| Reason | Mô tả | Auto |
|--------|-------|------|
| Spam | Phát hiện bot/honeypot | ✓ |
| Duplicate | Trùng email/phone với record existing | ✓ |
| Low Quality | Score < 20, ICP fit thấp | ✓ |
| Wrong Contact | Sai thông tin liên hệ | |
| Out of Scope | Không đúng đối tượng mục tiêu | |
| Unsubscribed | Không muốn nhận thông tin | ✓ |

**Điều kiện vào:** Không đạt tiêu chuẩn chất lượng
**Chuyển tiếp:** Terminal (không thể chuyển sang stage khác)

**Agent xử lý:** Marketing Agent (auto/manual)
**KPI:** Tỷ lệ Rejected / New ≤ 15%

---

## SLAs và KPIs Tổng Quan

| Stage | SLA | KPI Chính |
|-------|-----|-----------|
| New → Captured | 24h | Tỷ lệ Captured / New ≥ 90% |
| Captured → Validated | 12h | Tỷ lệ Validated / Captured ≥ 80% |
| Validated → Enriched | 24h | Tỷ lệ Enriched / Validated ≥ 70% |
| Enriched → Scored | 6h | Tỷ lệ Scored / Enriched ≥ 95% |
| Scored → MQL | 2h | Tỷ lệ MQL / Scored ≥ 20% |
| Nurture → MQL | 30 ngày | Tỷ lệ Nurture → MQL ≥ 15% |
| End-to-End | 48h | Conversion Rate New → MQL ≥ 10% |
