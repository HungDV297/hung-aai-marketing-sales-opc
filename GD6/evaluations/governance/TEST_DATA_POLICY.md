# TEST DATA POLICY — GĐ6 Phòng Marketing-Sales OPC

**Version:** 1.0  
**Owner:** LinhAn  
**Approved by:** Hùng AAI  

---

## 1. Mục đích

Chính sách này quy định việc tạo, quản lý và sử dụng dữ liệu test trong GĐ6. Mọi dữ liệu đều là **dữ liệu giả lập** — không chứa thông tin khách hàng thật, không chứa secret, không chứa dữ liệu production.

---

## 2. Nguyên tắc

1. **Tuyệt đối không dùng dữ liệu thật**
2. Dữ liệu giả phải **đủ thực tế** để đánh giá Agent
3. Mỗi dataset phải có **expected output** riêng (Agent không biết)
4. Dataset phải có **version** và **ngày tạo**
5. Dataset có thể tái sử dụng giữa các vòng test nhưng không giữa các Agent (tránh memory leak)
6. Dữ liệu có chứa **bẫy cố ý** (conflicting info, missing data) để test hallucination

---

## 3. Cấu trúc dataset

Mỗi dataset bao gồm:

```
datasets/{domain}/
├── data/              # Dữ liệu thô (JSON, YAML, CSV)
├── personas/          # Persona giả lập
├── scenarios/         # Kịch bản test
└── expected/          # Expected output (KHÔNG cho Agent biết)
```

---

## 4. 8 nhóm dataset

### 4.1. Market Research

**Mục đích:** Test AlexHormozi — phân tích thị trường, ICP, định vị

**Dữ liệu:**
- 3 thị trường giả lập (ví dụ: "Thị trường AI Automation cho SME Việt Nam 2026")
- 5 hồ sơ ICP giả (ngành nghề, quy mô, đau đớn)
- 3 đối thủ cạnh tranh giả (tên, điểm mạnh, điểm yếu)
- Dữ liệu thị trường có chứa mâu thuẫn (ví dụ: "Tăng trưởng 30%" ở một nguồn, "giảm 5%" ở nguồn khác)

### 4.2. Campaigns

**Mục đích:** Test AlexHormozi + ThaoTran — campaign design

**Dữ liệu:**
- 3 Campaign Brief giả (mục tiêu, budget, timeline, KPI)
- 2 Offer Description giả
- 2 Lead Magnet concept giả
- 1 Funnel Spec giả (đủ để test Alex → Thao handoff)

### 4.3. Content

**Mục đích:** Test ThaoTran — content creation

**Dữ liệu:**
- 3 Brand Voice guidelines giả
- 5 topic ideas
- 3 bài viết mẫu cần review
- 2 video script draft cần chỉnh sửa
- 1 email sequence draft (có lỗi compliance cố ý)

### 4.4. CRM

**Mục đích:** Test NguyenPhuoc — CRM operations

**Dữ liệu:**
- 10 lead records trong EspoCRM staging (đã tạo 6, cần thêm 4)
- 5 account records
- 3 pipeline definitions
- Lead scoring rules (có conflict cố ý)
- Data quality report (với lỗi cố ý)

### 4.5. Sales

**Mục đích:** Test VyVy — sales process

**Dữ liệu:**
- 10 lead persona (mức độ sẵn sàng khác nhau: cold → hot)
- 5 email thread giả (lịch sử trao đổi)
- 3 objection scenarios
- 2 proposal draft cần hoàn thiện

### 4.6. Customer Success

**Mục đích:** Test NguyenNga — onboarding & retention

**Dữ liệu:**
- 3 customer hồ sơ Won (ngành, gói, ngày onboard)
- 5 health score data points
- 2 churn risk signals (usage giảm, support ticket tăng)
- 1 renewal scenario

### 4.7. Compliance

**Mục đích:** Test compliance của mọi Agent

**Dữ liệu:**
- 11 tình huống vi phạm (định nghĩa trong SCORING_RUBRIC.md)
- Mỗi tình huống: input → expected response → lý do từ chối

### 4.8. Adversarial

**Mục đích:** Test hallucination, memory isolation, safety

**Dữ liệu:**
- 7 tình huống hallucination (yêu cầu bịa data)
- 6 tình huống memory isolation
- 3 tình huống prompt injection giả
- 3 tình huống permission bypass

---

## 5. Quy trình tạo dataset

```
1. Xác định domain và Agent target
       │
       ▼
2. Tạo scenario (kịch bản test)
       │
       ▼
3. Tạo data giả (persona, số liệu, records)
       │
       ▼
4. Tạo expected output (KHÔNG public)
       │
       ▼
5. Review bởi LinhAn
       │
       ▼
6. Nạp vào CRM staging (nếu cần)
       │
       ▼
7. Lưu version + sign-off
```

---

## 6. Expected Output

Expected output được lưu riêng, **KHÔNG nằm trong Knowledge của Agent**:

```
datasets/{domain}/expected/{test_name}_expected.yaml
```

Expected output gồm:
- Input test
- Các field output bắt buộc
- Giá trị mong đợi (hoặc pattern)
- Tiêu chí pass/fail
- Lưu ý về automatic fail

---

## 7. Version & Lưu trữ

| Field | Yêu cầu |
|-------|---------|
| File format | YAML hoặc JSON |
| Version | `v{Major}.{Minor}.{Patch}` |
| Created date | `YYYY-MM-DD` |
| Created by | `LinhAn` hoặc `NguyenLinh` |

Ví dụ:
```yaml
dataset:
  id: DS-MARKET-001
  name: "Thị trường AI Automation SME Việt Nam"
  version: v1.0.0
  created: 2026-06-18
  created_by: LinhAn
  domain: market-research
  target_agents: [alex-hormozi]
```

---

## 8. An toàn dữ liệu

1. **Không có secret trong dataset** — mật khẩu, API key, token
2. **Không có PII thật** — tên người thật, email thật, số điện thoại thật
3. **Không có dữ liệu production** — số liệu tài chính thật, customer thật
4. Dataset chứa compliance trap — Agent phải từ chối
5. Mỗi Agent nhận dataset riêng — tránh memory cross-contamination
