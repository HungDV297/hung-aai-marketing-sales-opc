# Sales Pipeline — Quy Trình Bán Hàng

## Tổng Quan

Pipeline Sales quản lý cơ hội bán hàng từ khi nhận MQL từ Marketing đến khi chốt (Won) hoặc mất (Lost).

## Sơ Đồ Pipeline

```
MQL ──> Contacted ──> MeetingDone ──> ProposalSent ──> Negotiation ──> ClosedWon
                                                                       │
                                                                       └──> ClosedLost
```

## Chi Tiết Từng Stage

### 1. MQL (Marketing Qualified Lead)
**Định nghĩa:** Lead đã được Marketing xác nhận chất lượng và bàn giao.

**Hành động:**
- Nhận lead từ Marketing Pipeline (handoff)
- Xem xét thông tin lead: score, source, campaign, enrichment data
- Xác nhận nhận lead (Accept) hoặc từ chối (Reject → trả về Marketing)
- Nếu accept: chuyển stage → Contacted
- Phân bổ Sales Agent (round-robin / industry / region)

**Điều kiện vào:** Lead được Marketing chuyển sang MQL
**Điều kiện ra:** Sales Agent đã nhận lead
**Chuyển tiếp:** → Contacted | → Rejected (trả Marketing)

**Agent xử lý:** Sales Agent
**Xác suất:** 10%
**SLA:** Nhận lead trong vòng 4h
**KPI:** Tỷ lệ Accept / Nhận ≥ 95%

---

### 2. Contacted (Đã liên hệ)
**Định nghĩa:** Sales Agent đã liên hệ thành công với khách hàng.

**Hành động:**
- Gọi điện / Email / LinkedIn outreach
- Giới thiệu bản thân và công ty
- Xác nhận nhu cầu cơ bản
- Đặt lịch hẹn demo/gặp mặt (nếu có hứng thú)
- Ghi nhận kết quả liên hệ vào Activity Log
- Nếu không liên hệ được sau 5 lần → đánh giá lại

**Kịch bản liên hệ:**
| Lần | Phương thức | Khoảng cách | Hành động nếu không phản hồi |
|-----|-------------|-------------|------------------------------|
| 1 | Email | Ngày 1 | Chờ 48h |
| 2 | Gọi điện | Ngày 3 | Để lại voicemail |
| 3 | Email + LinkedIn | Ngày 7 | Nhấn mạnh value prop |
| 4 | Gọi điện | Ngày 10 | Thử giờ khác |
| 5 | Email cuối | Ngày 14 | Break-up email |

**Điều kiện vào:** Sales Agent đã nhận lead
**Điều kiện ra:** Đã có phản hồi từ khách hàng
**Chuyển tiếp:** → MeetingDone (nếu đồng ý) | → ClosedLost (nếu từ chối / không phản hồi)

**Agent xử lý:** Sales Agent
**Xác suất:** 20%
**SLA:** Liên hệ lần đầu trong vòng 8h từ nhận lead
**KPI:** Tỷ lệ Contacted → MeetingDone ≥ 30%

---

### 3. MeetingDone (Đã gặp / Demo)
**Định nghĩa:** Đã thực hiện cuộc gặp/demo với khách hàng.

**Hành động:**
- Thực hiện demo sản phẩm
- Tìm hiểu sâu nhu cầu (discovery)
- Xác định budget, authority, need, timeline (BANT)
- Ghi nhận meeting notes
- Xác định next steps
- Gửi follow-up email trong vòng 24h

**BANT Check:**
| Tiêu chí | Câu hỏi | Ghi nhận |
|----------|---------|----------|
| Budget | Ngân sách dự kiến? | Ghi vào amount |
| Authority | Người ra quyết định? | Ghi vào contact |
| Need | Nhu cầu cụ thể? | Ghi vào description |
| Timeline | Thời gian dự kiến? | Ghi vào expectedCloseDate |

**Điều kiện vào:** Khách hàng đồng ý gặp/demo
**Điều kiện ra:** Đã hoàn thành meeting, có BANT info
**Chuyển tiếp:** → ProposalSent (nếu positive) | → ClosedLost (nếu negative / no fit)

**Agent xử lý:** Sales Agent
**Xác suất:** 40%
**SLA:** Gửi follow-up trong vòng 24h sau meeting
**KPI:** Tỷ lệ MeetingDone → ProposalSent ≥ 50%

---

### 4. ProposalSent (Đã gửi đề xuất)
**Định nghĩa:** Đã gửi proposal/báo giá cho khách hàng.

**Hành động:**
- Soạn proposal: giải pháp, pricing, timeline, terms
- Gửi qua email (kèm theo dõi email open/click)
- Theo dõi phản hồi trong vòng 7 ngày
- Nếu không phản hồi sau 7 ngày → follow-up call
- Relate sản phẩm vào Opportunity (qua OpportunityLineItem)

**Điều kiện vào:** Khách hàng yêu cầu proposal
**Điều kiện ra:** Đã gửi proposal và nhận phản hồi
**Chuyển tiếp:** → Negotiation (nếu khách hàng quan tâm) | → ClosedLost (nếu từ chối / không phản hồi)

**Agent xử lý:** Sales Agent
**Xác suất:** 60%
**SLA:** Gửi proposal trong vòng 48h từ meeting
**KPI:** Tỷ lệ ProposalSent → Negotiation ≥ 40%

---

### 5. Negotiation (Đàm phán)
**Định nghĩa:** Đang đàm phán về giá, điều khoản, hợp đồng.

**Hành động:**
- Đàm phán giá cả, chiết khấu
- Đàm phán điều khoản hợp đồng
- Thương lượng thời gian bàn giao
- Phối hợp với Legal nếu cần
- Ghi nhận thông tin đối thủ cạnh tranh (competitorInfo)
- Cập nhật amount khi có thay đổi

**Điều kiện vào:** Khách hàng quan tâm và muốn thương lượng
**Điều kiện ra:** Đồng ý hoặc không đồng ý
**Chuyển tiếp:** → ClosedWon (nếu đồng ý) | → ClosedLost (nếu không đồng ý)

**Agent xử lý:** Sales Agent + Manager (nếu chiết khấu > 20%)
**Xác suất:** 80%
**SLA:** Không quá 14 ngày trong negotiation
**KPI:** Tỷ lệ Negotiation → ClosedWon ≥ 60%

---

### 6. ClosedWon (Đã chốt)
**Định nghĩa:** Đã ký hợp đồng, chốt deal thành công.

**Hành động:**
- Cập nhật closedAt = current datetime
- Xác nhận amount cuối cùng
- Ghi nhận sản phẩm/dịch vụ đã bán
- Gửi thông báo cho team (Slack/Email)
- Chuyển thông tin cho CS team (handoff)
- Tạo Onboarding record
- Cập nhật Campaign metrics (totalRevenue, ROI)
- Gửi welcome email cho khách hàng

**Điều kiện vào:** Khách hàng đồng ý ký hợp đồng
**Chuyển tiếp:** → CS Pipeline (Won Handoff)

**Agent xử lý:** Sales Agent → CS Agent (handoff)
**Xác suất:** 100%
**SLA:** Bàn giao CS trong vòng 24h
**KPI:** Win Rate = ClosedWon / (ClosedWon + ClosedLost) ≥ 25%

---

### 7. ClosedLost (Mất cơ hội)
**Định nghĩa:** Cơ hội không thành công.

**Hành động:**
- Cập nhật closedAt = current datetime
- Ghi nhận lostReason (bắt buộc)
- Ghi nhận lostReasonDetail (chi tiết)
- Ghi nhận competitor nếu có
- Nếu lost vì giá: ghi nhận mức giá đối thủ
- Gửi thông báo cho Marketing để phân tích
- Lưu vào database để phân tích sau này

**Lost Reasons:**
| Reason | Mô tả | Thường do |
|--------|-------|-----------|
| Price | Giá quá cao so với đối thủ | Định giá / Competitor |
| No Need | Khách hàng không có nhu cầu thực sự | Qualification |
| Competitor | Chọn đối thủ cạnh tranh | Product / Pricing |
| Budget | Không có ngân sách | Timing / Qualification |
| Timing | Thời điểm chưa phù hợp | Timing |
| No Decision | Không đưa ra quyết định | Authority / Urgency |
| Other | Lý do khác | — |

**Điều kiện vào:** Không thể chốt deal
**Chuyển tiếp:** Terminal

**Agent xử lý:** Sales Agent
**SLA:** Ghi nhận lý do trong vòng 24h
**KPI:** Tỷ lệ có lostReason = 100%

---

## SLAs và KPIs Tổng Quan

| Stage | SLA | Xác suất | KPI Chính |
|-------|-----|----------|-----------|
| MQL → Contacted | 8h | 10% | Accept Rate ≥ 95% |
| Contacted → MeetingDone | 14 ngày | 20% | Conversion ≥ 30% |
| MeetingDone → ProposalSent | 48h | 40% | Conversion ≥ 50% |
| ProposalSent → Negotiation | 7 ngày | 60% | Conversion ≥ 40% |
| Negotiation → Closed | 14 ngày | 80% | Win Rate ≥ 60% |
| End-to-End | 45 ngày | — | Win Rate ≥ 25% |

## Handoff giữa Marketing và Sales

```
Marketing Pipeline: MQL ──┐
                           ├──> Sales Pipeline: MQL
                           │
                    [Handoff Point]
                    - Chuyển Lead + Contact + Account + Opportunity
                    - Ghi nhận thời gian handoff
                    - Sales có 4h để Accept/Reject
                    - Nếu Reject: trả về Marketing kèm lý do
```
