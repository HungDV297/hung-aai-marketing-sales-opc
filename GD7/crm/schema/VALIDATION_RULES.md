# Quy Tắc Validation CRM

## 1. Email Mask

**Format:**
```
^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$
```

**Rules:**
- Phần local (trước @): chữ cái, số, dấu chấm (.), gạch dưới (_), phần trăm (%), cộng (+), gạch ngang (-)
- Phần domain (sau @): chữ cái, số, dấu chấm (.), gạch ngang (-)
- TLD: tối thiểu 2 ký tự chữ cái
- Tổng độ dài tối đa: 255 ký tự
- Không cho phép email dùng một lần (throwaway): block danh sách đen domain (mailinator.com, guerrillamail.com, ...)
- Chuẩn hóa: tự động lowercase trước khi lưu
- Unique trên toàn hệ thống cho Lead và Contact (riêng biệt)

**Entities áp dụng:** Lead, Contact, Account, User

## 2. Phone Mask

**Format:**
```
^\+?[0-9]{7,15}$
```

**Rules:**
- Chỉ chấp nhận chữ số (0-9)
- Dấu + ở đầu là tùy chọn (mã quốc gia)
- Tổng chiều dài: 7-15 ký tự
- Việt Nam: bắt buộc nhập đúng format số Việt Nam nếu không có mã quốc gia
  - Số di động: 03x, 05x, 07x, 08x, 09x (10 số)
  - Số cố định: 02x + số (11 số)
- Tự động format hiển thị: +84 XX XXX XXXX
- Không chấp nhận: chữ cái, khoảng trắng, dấu ngoặc, dấu gạch ngang

**Entities áp dụng:** Lead, Contact, Account

## 3. Score Range

| Entity | Field | Min | Max | Default | Step |
|--------|-------|-----|-----|---------|------|
| Lead | score | 0 | 100 | 0 | 1 |
| Opportunity | probability | 0 | 100 | (auto theo stage) | 1 |
| CustomerHealth | healthScore | 0 | 100 | 50 | 1 |
| CustomerHealth | npsScore | 0 | 10 | null | 1 |
| CustomerHealth | productUsageRate | 0.00 | 100.00 | null | 0.01 |
| CustomerHealth | renewalProbability | 0.00 | 100.00 | null | 0.01 |
| Case | satisfactionScore | 1 | 5 | null | 1 |

**Score → HealthStatus mapping:**
| Score | HealthStatus | Ý nghĩa |
|-------|-------------|---------|
| 70-100 | Healthy | Khách hàng tốt, sử dụng tích cực |
| 40-69 | AtRisk | Có dấu hiệu giảm tương tác |
| 1-39 | Critical | Nguy cơ cao mất khách hàng |
| 0 | Churned | Đã mất khách hàng |

**Score → ChurnRisk mapping:**
| renewalProbability | ChurnRisk |
|-------------------|-----------|
| >=80% | Low |
| 60-79% | Medium |
| 30-59% | High |
| <30% | VeryHigh |

## 4. Probability tự động theo Stage

| Stage | Probability | Ghi chú |
|-------|-------------|---------|
| MQL | 10% | Tiếp cận ban đầu |
| Contacted | 20% | Đã liên hệ |
| MeetingDone | 40% | Đã gặp/gọi demo |
| ProposalSent | 60% | Đã gửi proposal |
| Negotiation | 80% | Đang đàm phán |
| ClosedWon | 100% | Đã chốt |
| ClosedLost | 0% | Mất cơ hội |

Người dùng có thể ghi đè probability thủ công, nhưng sẽ được reset về giá trị mặc định nếu stage thay đổi.

## 5. Stage Transition Rules

### Lead Status Transitions

```
New ──> Captured ──> Validated ──> Enriched ──> Scored ──> MQL
                                        │                    │
                                        │                    ├──> Nurture
                                        │                    │
                                        │                    └──> Rejected
                                        │
                                        └──> Rejected
```

**Quy tắc:**
- Chỉ chuyển tiếp tiến (forward), không được quay lại stage trước
- Từ Scored chỉ được chuyển sang MQL hoặc Rejected
- Từ Nurture có thể quay lại Scored (nếu lead đã đủ điểm)
- Rejected là terminal — không thể chuyển sang stage khác
- Bắt buộc ghi lý do khi chuyển sang Rejected

### Opportunity Stage Transitions

```
MQL ──> Contacted ──> MeetingDone ──> ProposalSent ──> Negotiation ──> ClosedWon
                                                                       │
                                                                       └──> ClosedLost
```

**Quy tắc:**
- Chỉ chuyển tiếp tiến (forward)
- Có thể skip stage (vd: MQL → MeetingDone nếu đã có sẵn mối quan hệ)
- Từ Negotiation chỉ được chọn ClosedWon hoặc ClosedLost
- ClosedWon và ClosedLost là terminal — không thể chuyển tiếp
- Khi chuyển sang ClosedLost, bắt buộc nhập lostReason
- Khi chuyển sang ClosedWon, bắt buộc ghi nhận closedAt
- Không thể chuyển từ ClosedWon/Lost sang stage khác

### Customer Health Status Transitions

```
Healthy ──> AtRisk ──> Critical ──> Churned
   │           │           │
   └─── Any ───┘           │
                           └─── (từ Critical có thể về AtRisk nếu cải thiện)
```

**Quy tắc:**
- Có thể chuyển từ Healthy trực tiếp xuống Critical (nếu sự cố nghiêm trọng)
- Có thể chuyển từ AtRisk/Critical về Healthy nếu score cải thiện >=70
- Churned là terminal
- Khi chuyển sang Churned, hệ thống tự động gửi thông báo cho team CS và Sales

## 6. Kiểm Tra Toàn Vẹn Dữ Liệu

| Rule | Mô tả | Trigger |
|------|-------|---------|
| Unique Email | Email không trùng trong Lead và Contact | Before Insert/Update |
| Unique Campaign ID | CAMP-YYYY-NNN không trùng | Before Insert Campaign |
| Lead Source bắt buộc | sourceId phải đúng format SRC-* | Before Insert Lead |
| Amount dương | Opportunity.amount >= 0 | Before Insert/Update |
| ExpectedCloseDate tương lai | expectedCloseDate >= hôm nay | Before Insert/Update |
| Onboarding date hợp lệ | completedDate > startDate | Before Insert/Update |
| Stage-probability sync | Khi stage đổi, probability tự sync (trừ khi đã ghi đè) | After Update Opportunity |
| Cascade delete protection | Không cho xóa Account đang có Opportunity active | Before Delete Account |
| Score giới hạn | score không vượt quá 100 | Before Insert/Update |

## 7. Validation theo Nghiệp Vụ

| Tình huống | Hành động |
|------------|-----------|
| Email không hợp lệ | Chặn tạo/sửa, trả lỗi "Email không đúng định dạng" |
| SDT không hợp lệ | Chặn tạo/sửa, trả lỗi "Số điện thoại không đúng định dạng" |
| Chuyển stage sai luồng | Chặn, trả lỗi "Không thể chuyển từ stage X sang Y" |
| Thiếu lý do từ chối | Chặn khi Rejected/ClosedLost không có lý do |
| Score ngoài khoảng | Tự động clamp về 0 hoặc 100 |
| Trùng email | Cảnh báo "Email đã tồn tại trong hệ thống", không chặn (cho phép trùng nếu khác entity type) |
