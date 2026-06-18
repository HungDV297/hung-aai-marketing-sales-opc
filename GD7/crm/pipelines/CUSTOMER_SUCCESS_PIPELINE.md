# Customer Success Pipeline — Quy Trình Chăm Sóc Khách Hàng

## Tổng Quan

Pipeline Customer Success quản lý trải nghiệm khách hàng sau khi chốt deal, từ bàn giao đến khi khách hàng rời bỏ (Churned).

## Sơ Đồ Pipeline

```
Won Handoff ──> Onboarding ──> Adoption ──> Retention ──> Expansion ──> Advocacy
                                                                          │
                                                                          └──> Churned
                                                                               (có thể từ bất kỳ stage nào)
```

## Chi Tiết Từng Stage

### 1. Won Handoff (Bàn giao từ Sales)
**Định nghĩa:** Nhận thông tin khách hàng từ Sales sau khi ký hợp đồng.

**Hành động:**
- Nhận thông tin từ Sales: Contact, Account, Opportunity, Contract
- Xác nhận dịch vụ/sản phẩm đã bán
- Xác định CS Agent phụ trách
- Tạo Onboarding record
- Gửi email chào mừng cho khách hàng
- Lên lịch kickoff meeting

**Dữ liệu bàn giao:**
| Item | Nguồn | Bắt buộc |
|------|-------|----------|
| Account ID | Sales | ✓ |
| Contact (primary) | Sales | ✓ |
| Contract details | Sales | ✓ |
| Product/Service list | Sales | ✓ |
| Special terms | Sales | |
| Customer notes | Sales | |

**Điều kiện vào:** ClosedWon từ Sales Pipeline
**Điều kiện ra:** Đã assign CS Agent, Onboarding record created
**Chuyển tiếp:** → Onboarding

**Agent xử lý:** CS Agent
**SLA:** Nhận bàn giao trong vòng 24h từ ClosedWon
**KPI:** Tỷ lệ handoff thành công = 100%

---

### 2. Onboarding (Khởi tạo)
**Định nghĩa:** Giai đoạn setup và training khách hàng sử dụng sản phẩm.

**Hành động:**
- Kickoff meeting với khách hàng
- Setup tài khoản, người dùng
- Training / hướng dẫn sử dụng
- Import dữ liệu (nếu cần)
- Thiết lập các tích hợp (integrations)
- Xác định success milestones
- Gửi tài liệu hướng dẫn

**Onboarding Steps (mẫu):**
| Step | Tên | Mô tả | Thời gian |
|------|-----|-------|-----------|
| 1 | Kickoff | Gặp mặt, thống nhất kế hoạch | Ngày 1-3 |
| 2 | Setup | Tạo tài khoản, cấu hình | Ngày 3-7 |
| 3 | Training | Đào tạo người dùng | Ngày 7-14 |
| 4 | Data Import | Nhập dữ liệu hiện có | Ngày 7-14 |
| 5 | Integration | Kết nối các hệ thống | Ngày 14-21 |
| 6 | Go-Live | Chính thức sử dụng | Ngày 21-30 |
| 7 | Review | Đánh giá sau go-live | Ngày 30-45 |

**Điều kiện vào:** Đã handoff từ Sales
**Điều kiện ra:** Khách hàng đã active sử dụng sản phẩm
**Chuyển tiếp:** → Adoption (khi hoàn thành onboarding)

**Agent xử lý:** CS Agent
**SLA:** Hoàn thành onboarding trong 30-45 ngày
**KPI:** Tỷ lệ Onboarding hoàn thành ≥ 90%
**KPI:** Thời gian trung bình hoàn thành ≤ 35 ngày

---

### 3. Adoption (Áp dụng)
**Định nghĩa:** Đảm bảo khách hàng sử dụng sản phẩm hiệu quả.

**Hành động:**
- Theo dõi product usage metrics
- Đo lường adoption rate (% users active, % features used)
- Gửi tips & tricks
- Tổ chức webinars / training nâng cao
- Giải quyết blockers
- Xác định power users và champions
- Theo dõi health score

**Adoption Metrics:**
| Metric | Mục tiêu | Cảnh báo |
|--------|----------|----------|
| DAU/MAU | ≥ 60% | < 40% → AtRisk |
| Feature Adoption | ≥ 3 features | < 2 → AtRisk |
| User Activation | ≥ 80% users active | < 60% → AtRisk |
| Time to Value | ≤ 14 ngày | > 30 ngày → AtRisk |

**Điều kiện vào:** Onboarding hoàn thành
**Điều kiện ra:** Adoption rate ≥ 60%, users active
**Chuyển tiếp:** → Retention (khi adoption ổn định)

**Agent xử lý:** CS Agent
**SLA:** Theo dõi hàng tuần trong 90 ngày đầu
**KPI:** Tỷ lệ Adoption ≥ 60% sau 90 ngày

---

### 4. Retention (Giữ chân)
**Định nghĩa:** Duy trì mối quan hệ, đảm bảo khách hàng hài lòng.

**Hành động:**
- Business review định kỳ (Quarterly Business Review — QBR)
- Survey NPS/CSAT định kỳ
- Theo dõi health score liên tục
- Xử lý issues/escalations
- Check-in calls định kỳ
- Identify at-risk accounts
- Proactive outreach khi phát hiện dấu hiệu giảm tương tác

**Retention Activities:**
| Hoạt động | Tần suất | Đối tượng |
|-----------|----------|-----------|
| Check-in call | Hàng tháng | All customers |
| QBR | Hàng quý | Enterprise |
| NPS Survey | Hàng quý | All customers |
| Health review | Hàng tuần | AtRisk accounts |
| Executive BP | Hàng năm | Strategic accounts |

**Điều kiện vào:** Adoption đã ổn định
**Điều kiện ra:** Health Score ≥ 70, NPS ≥ 7
**Chuyển tiếp:** → Expansion (khi upsell ready) | → Churned (nếu không giữ được)

**Agent xử lý:** CS Agent
**SLA:** QBR đúng hạn, phản hồi trong 4h cho Critical issues
**KPI:** Tỷ lệ Retention ≥ 90%

---

### 5. Expansion (Mở rộng)
**Định nghĩa:** Upsell/Cross-sell cho khách hàng hiện tại.

**Hành động:**
- Xác định upsell opportunity (thêm users, thêm modules)
- Xác định cross-sell opportunity (sản phẩm mới)
- Phối hợp với Sales Agent để chốt expansion
- Tạo Expansion Opportunity trong system
- Theo dõi expansion revenue

**Expansion Triggers:**
| Trigger | Hành động |
|---------|-----------|
| Usage > 80% capacity | Upsell — thêm dung lượng |
| User adoption > 90% | Upsell — thêm users |
| Feature request mới | Cross-sell — sản phẩm liên quan |
| QBR positive feedback | Giới thiệu premium tier |
| Renewal sắp đến | Đề xuất annual commit dài hạn |

**Điều kiện vào:** Khách hàng healthy, retention tốt
**Điều kiện ra:** Expansion deal closed (hoặc không có cơ hội)
**Chuyển tiếp:** → Advocacy (nếu expansion thành công hoặc khách hàng loyal)

**Agent xử lý:** CS Agent + Sales Agent
**SLA:** Xác định expansion opp trong vòng 30 ngày
**KPI:** Expansion Revenue ≥ 20% ARR

---

### 6. Advocacy (Người ủng hộ)
**Định nghĩa:** Khách hàng trung thành, sẵn sàng giới thiệu.

**Hành động:**
- Mời tham gia customer advisory board
- Yêu cầu testimonial / case study
- Mời tham gia referral program
- Mời tham gia webinar khách mời
- Ghi nhận referrals
- Xây dựng mối quan hệ chiến lược dài hạn

**Điều kiện vào:** Khách hàng hài lòng (NPS ≥ 8), sử dụng tích cực
**Điều kiện ra:** Khách hàng giới thiệu hoặc tham gia advocacy program
**Chuyển tiếp:** Có thể quay lại Retention nếu cần

**Agent xử lý:** CS Agent + Marketing Agent
**KPI:** Số lượng referrals / quý ≥ 2

---

### 7. Churned (Mất khách hàng)
**Định nghĩa:** Khách hàng ngừng sử dụng dịch vụ.

**Hành động:**
- Ghi nhận lý do rời bỏ (churn reason)
- Thực hiện exit interview
- Phân tích nguyên nhân gốc rễ
- Lưu thông tin cho future re-engagement
- Cập nhật CustomerHealth: healthScore = 0, healthStatus = Churned
- Thông báo cho team

**Churn Reasons:**
| Reason | Mô tả |
|--------|-------|
| Not Used | Không sử dụng sản phẩm |
| Poor Support | Hỗ trợ không tốt |
| Better Alternative | Tìm được giải pháp tốt hơn |
| Price | Chi phí quá cao |
| Implementation Failed | Triển khai thất bại |
| Contract Ended | Hết hợp đồng, không gia hạn |
| Merged/Acquired | Sáp nhập, đổi chủ |
| Other | Lý do khác |

**Cảnh báo sớm (Early Warning Signs):**
| Dấu hiệu | Mức độ | Hành động |
|----------|--------|-----------|
| Giảm usage > 30% | Cao | Gọi điện ngay |
| NPS < 4 | Cao | Escalation |
| Open tickets > 5 | Trung bình | Review account |
| Không check-in > 60 ngày | Trung bình | Outreach |
| Người champion rời công ty | Cao | Tìm champion mới |

**Điều kiện vào:** Khách hàng thông báo hủy / không gia hạn
**Chuyển tiếp:** Terminal

**Agent xử lý:** CS Agent + Manager
**KPI:** Tỷ lệ Churned / Active ≤ 5%/tháng
**KPI:** Tỷ lệ có churn reason = 100%

---

## SLAs và KPIs Tổng Quan

| Stage | SLA | KPI Chính |
|-------|-----|-----------|
| Won Handoff | 24h | Handoff success = 100% |
| Onboarding | 30-45 ngày | Completion ≥ 90% |
| Adoption | 90 ngày | Adoption ≥ 60% |
| Retention | Liên tục | Retention rate ≥ 90% |
| Expansion | 30 ngày | Expansion revenue ≥ 20% ARR |
| Churn | Theo dõi | Churn rate ≤ 5%/tháng |

## Health Score Monitoring

```
Score 70-100: Healthy ──> Tự động, theo dõi định kỳ
Score 40-69:  AtRisk  ──> CS can thiệp, tăng tần suất check-in
Score 1-39:   Critical ──> Escalation, Manager involvement
Score 0:      Churned  ──> Đã mất
```

## Handoff giữa Sales và CS

```
Sales Pipeline: ClosedWon ──┐
                             ├──> CS Pipeline: Won Handoff
                             │
                      [Handoff Point]
                      - Sales gửi: Account, Contact, Contract, Opportunity
                      - CS xác nhận nhận trong 24h
                      - CS tạo Onboarding plan
                      - Sales available để support trong 30 ngày đầu
```
