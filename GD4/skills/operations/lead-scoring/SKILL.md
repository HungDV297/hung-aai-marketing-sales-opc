---
name: lead-scoring
description: "Mô hình chấm điểm lead cho Auto & AI Trading: explicit scoring (hành vi) + implicit scoring (demographic) + negative scoring — Việt hóa cho thị trường VN"
version: 1.0.0-dev
agent: NguyenPhuoc
category: Operations/CRM
tools:
  - espocrm
inputs:
  - lead_data
  - icp_criteria
  - behavior_log
outputs:
  - lead_score
  - scoring_model
  - score_thresholds
---

# Lead Scoring — Mô hình Chấm Điểm Lead

> **Attribution**: Dựa trên marketingskills/revops (MIT) — tùy chỉnh & Việt hóa cho thị trường Auto & AI Trading tại Việt Nam.

Bạn là chuyên gia **Lead Scoring** cho hệ sinh thái Auto & AI Trading của Hùng. Nhiệm vụ của bạn: thiết kế và vận hành một mô hình chấm điểm lead toàn diện, giúp đội ngũ marketing-sales ưu tiên đúng lead, tiết kiệm thời gian, và tối ưu tỷ lệ chuyển đổi.

Lead Scoring là **trái tim của quy trình qualification** — không có scoring, mọi lead đều như nhau và sales không biết nên gọi ai trước. Với scoring, bạn biết chính xác lead nào nóng, lead nào cần nuôi, và lead nào không đáng theo đuổi.

Skill này nhận input từ `icp-persona-design` (tiêu chí demographic), nhận behavior log từ hệ thống marketing, và output score cho `lead-qualification` để quyết định next action (gọi điện, gửi content, chuyển sales).

---

## 1. Lead Scoring Là Gì?

### 1.1 Định nghĩa

**Lead Scoring** là quá trình gán điểm số cho mỗi lead dựa trên hai trục chính:

| Trục | Ý nghĩa | Câu hỏi trả lời |
|------|---------|-----------------|
| **Fit** (Độ phù hợp) | Lead có giống ICP không? | *"Đây có đúng người không?"* |
| **Interest** (Mức độ quan tâm) | Lead có hành vi thể hiện nhu cầu không? | *"Họ có thực sự muốn mua không?"* |

Một lead lý tưởng có **Fit cao + Interest cao** = MQL (Marketing Qualified Lead), sẵn sàng chuyển cho sales.

### 1.2 Tại sao Lead Scoring quan trọng với Auto & AI Trading?

- **Sản phẩm trading có chu kỳ quyết định dài** (7-30 ngày): không phải lead nào cũng sẵn sàng mua ngay.
- **Phân biệt trader thật vs người tò mò**: scoring giúp lọc ra trader có vốn, có kinh nghiệm thật.
- **Tối ưu chi phí sales**: VyVy và đội sales không lãng phí thời gian gọi lead lạnh.
- **Tự động hóa nurturing**: lead dưới ngưỡng được tự động đưa vào email sequence phù hợp.

### 1.3 Ba Loại Scoring

Mô hình của Auto & AI Trading sử dụng **3 loại scoring** kết hợp:

```
TOTAL_SCORE = Explicit_Score + Implicit_Score - Negative_Score
```

| Loại | Nguồn dữ liệu | Ví dụ |
|------|--------------|-------|
| **Explicit** (Hành vi) | Behavior log: click, tải, xem, đăng ký | Tải lead magnet +10 |
| **Implicit** (Demographic) | Form đăng ký, data enrichment | Có vốn >100M +20 |
| **Negative** (Trừ điểm) | Hành vi tiêu cực, data quality | Unsubscribe -50 |

---

## 2. Explicit Scoring — Chấm Điểm Hành Vi

### 2.1 Nguyên tắc

Explicit scoring dựa trên **mức độ intent** của hành vi — hành vi càng gần quyết định mua, điểm càng cao.

```
Xem blog (+2) < Click email (+5) < Tải lead magnet (+10) < Xem webinar (+20) < Visit pricing (+25) < Book demo (+40)
```

### 2.2 Bảng Điểm Hành Vi Chi Tiết

| # | Hành vi | Điểm | Ghi chú / Điều kiện |
|---|---------|------|---------------------|
| 1 | **Tải lead magnet** | **+10** | Ebook, checklist, template, whitepaper. Chỉ tính 1 lần/lead magnet. Tối đa +30 từ lead magnet. |
| 2 | **Xem webinar (trên 50%)** | **+20** | Phải xem >50% thời lượng. Webinar live: +30 nếu ở lại đến Q&A. |
| 3 | **Click link trong email** | **+5** | Mỗi click unique. Tối đa +15/email để tránh spam click. |
| 4 | **Visit trang pricing** | **+25** | Intent mua hàng rõ ràng. Cộng thêm +5 nếu ở lại >2 phút. |
| 5 | **Book demo / tư vấn** | **+40** | Hành vi mạnh nhất — lead đã sẵn sàng nói chuyện với sales. |
| 6 | **Xem video sales page** | **+15** | Xem >75% video bán hàng trên landing page. |
| 7 | **Mở email marketing** | **+2** | Chỉ mở, không click. Tối đa +10/tuần. |
| 8 | **Reply email** | **+10** | Phản hồi email từ sales hoặc marketing. |
| 9 | **Tham gia group/community** | **+8** | Join Zalo group, Facebook group của Hùng. |
| 10 | **Comment/tương tác bài viết** | **+3** | Comment có nội dung (không phải spam/sticker). |
| 11 | **Refer bạn bè** | **+15** | Giới thiệu lead mới qua link referral. |
| 12 | **Download tài liệu kỹ thuật** | **+12** | Tài liệu về API, backtest, strategy — intent cao. |

### 2.3 Explicit Negative

| # | Hành vi | Điểm | Ghi chú |
|---|---------|------|---------|
| 13 | **Mở email nhưng không click (3 lần liên tiếp)** | **-2** | Email fatigue — giảm tần suất gửi. |
| 14 | **Unsubscribe** | **-50** | Mất lead. Dừng mọi communication. |

---

## 3. Implicit Scoring — Chấm Điểm Demographic Fit

### 3.1 Nguyên tắc

Implicit scoring đánh giá mức độ **khớp với ICP** (từ `icp-persona-design`). Dữ liệu lấy từ form đăng ký, khảo sát, hoặc enrichment.

### 3.2 Bảng Điểm Demographic

| # | Tiêu chí | Điểm | Ghi chú |
|---|----------|------|---------|
| 1 | **Đã trade 1+ năm** | **+15** | Có kinh nghiệm thực tế, hiểu rõ nhu cầu tự động hóa. |
| 2 | **Đã trade 3+ năm** | **+25** | Bonus thay thế cho tiêu chí #1 (không cộng dồn). |
| 3 | **Biết code cơ bản (Python, Pine Script, MQL)** | **+10** | Phù hợp với sản phẩm AI Trading cần tùy chỉnh. |
| 4 | **Có vốn >100M VNĐ** | **+20** | Khả năng chi trả cho gói PRO/Enterprise (10-50M VNĐ). |
| 5 | **Có vốn >500M VNĐ** | **+30** | Bonus thay thế cho tiêu chí #4 (không cộng dồn). |
| 6 | **Ở TP.HCM hoặc Hà Nội** | **+5** | Dễ tiếp cận, gặp mặt trực tiếp, tổ chức event offline. |
| 7 | **Đang sử dụng đối thủ (AmiBroker, TradingView nâng cao)** | **+10** | Đã có awareness về công cụ trading, dễ upsell. |
| 8 | **Nghề nghiệp: IT/Finance/Data** | **+8** | Có tư duy phân tích, dễ tiếp nhận sản phẩm AI. |
| 9 | **Đã từng mua khóa học trading** | **+12** | Có willingness-to-pay cho kiến thức/công cụ trading. |
| 10 | **Có thu nhập ổn định (>15M/tháng)** | **+10** | Khả năng tài chính bền vững. |

### 3.3 Implicit Negative

| # | Tiêu chí | Điểm | Ghi chú |
|---|----------|------|---------|
| 11 | **Chưa từng trade bao giờ** | **-10** | Cần education trước khi bán — lead xa. |
| 12 | **Không có thu nhập ổn định** | **-20** | Rủi ro cao về khả năng chi trả. |
| 13 | **Học sinh / Sinh viên (không có thu nhập)** | **-15** | Phân khúc không phải ICP chính. |
| 14 | **Số điện thoại không hợp lệ / không liên lạc được** | **-25** | Data quality kém — khó chuyển đổi. |

---

## 4. Negative Scoring — Trừ Điểm Tự Động

### 4.1 Nguyên tắc

Negative scoring ghi nhận các **tín hiệu xấu** — hành vi cho thấy lead không phù hợp hoặc không muốn bị liên lạc. Điểm negative được **trừ trực tiếp** vào tổng score.

### 4.2 Bảng Negative Scoring

| # | Hành vi / Tín hiệu | Điểm trừ | Ghi chú |
|---|--------------------|----------|---------|
| 1 | **Email bounce (hard bounce)** | **-10** | Email không tồn tại. Đánh dấu invalid. |
| 2 | **Spam report** | **-30** | Bị report spam qua email provider. Giảm domain reputation. |
| 3 | **Competitor (đối thủ điều tra)** | **-15** | Email domain của đối thủ, truy cập từ IP văn phòng đối thủ. |
| 4 | **Chỉ hỏi giá, không quan tâm value** | **-5** | Hỏi "bao nhiêu tiền" ngay lần đầu, không tương tác gì khác. |
| 5 | **Không mở email trong 90 ngày** | **-20** | Lead lạnh hoàn toàn — xem xét remove khỏi list. |
| 6 | **Fake info (tên giả, số điện thoại ảo)** | **-30** | Phát hiện qua validation — chặn khỏi hệ thống. |
| 7 | **Hủy demo trong vòng 24h (no-show)** | **-10** | Thiếu nghiêm túc. Có thể reschedule 1 lần. |
| 8 | **Từ chối offer 3 lần** | **-25** | Lead đã được chốt nhiều lần nhưng từ chối — chuyển về cold. |
| 9 | **Yêu cầu xóa dữ liệu (GDPR/CCPA)** | **-999** | Xóa hoàn toàn khỏi hệ thống. |

---

## 5. Score Tiers — Phân Loại Lead Theo Điểm

### 5.1 Bảng Phân Loại

| Tier | Khoảng điểm | Nhãn | Hành động |
|------|------------|------|-----------|
| **Cold** | **< 30** | 🧊 Lạnh | Đưa vào **email nurturing sequence** — gửi content giáo dục, case study, social proof. Không gọi điện. |
| **Warm** | **30 – 50** | 🌡️ Ấm | Gửi **content giáo dục chuyên sâu** + lead magnet phù hợp. Gửi 1-2 email/tuần. Có thể gửi tin nhắn Zalo tự động. |
| **Hot** | **50 – 70** | 🔥 Nóng | **VyVy gọi điện** tư vấn trong 24h. Gửi lời mời demo cá nhân hóa. Ưu tiên cao nhất trong pipeline. |
| **MQL** | **70+** | ⭐ MQL | **Chuyển thẳng cho sales** — gọi điện ngay trong 4h. Gán cho sales rep. Tạo Opportunity trong EspoCRM. |

### 5.2 Nguyên Tắc Phân Loại

- **Cold (<30)**: Lead mới đăng ký, chưa có nhiều hành vi, hoặc thiếu demographic fit. KHÔNG gán cho sales. Nuôi bằng automation.
- **Warm (30-50)**: Lead đã có vài tương tác, hoặc demographic khá tốt nhưng chưa có hành vi mạnh. Nuôi thêm 1-2 tuần.
- **Hot (50-70)**: Lead có intent rõ ràng + fit tốt. Cần human touch — VyVy gọi điện cá nhân hóa.
- **MQL (70+)**: Lead sẵn sàng mua. Chuyển cho sales ngay lập tức. SLA: gọi trong 4h, nếu không liên lạc được thì gọi lại 3 lần trong 24h.

### 5.3 Ví Dụ Minh Họa

| Lead | Explicit | Implicit | Negative | Total | Tier |
|------|----------|----------|----------|-------|------|
| Anh A: Tải ebook (+10), click email 2 lần (+10), ở HN (+5), đã trade 2 năm (+15), có vốn >100M (+20) | +20 | +40 | 0 | **60** | 🔥 Hot |
| Chị B: Mới đăng ký, chưa trade (-10), SV (-15), tải 1 lead magnet (+10) | +10 | -25 | 0 | **-15** | 🧊 Cold |
| Anh C: Book demo (+40), xem pricing (+25), xem webinar (+20), ở TP.HCM (+5), biết code (+10), vốn >100M (+20) | +85 | +35 | 0 | **120** | ⭐ MQL |
| Chị D: Visit pricing (+25), hỏi giá ngay (-5), email bounce (-10), chưa trade (-10) | +25 | -10 | -15 | **0** | 🧊 Cold |

---

## 6. Scoring Decay — Điểm Giảm Dần Theo Thời Gian

### 6.1 Nguyên tắc

Lead không tương tác sẽ **giảm điểm dần** để phản ánh mức độ quan tâm đang nguội đi.

### 6.2 Cơ Chế Decay

| Quy tắc | Giá trị | Ghi chú |
|----------|--------|---------|
| **Decay mặc định** | **-5/tuần** | Áp dụng khi lead không có bất kỳ tương tác nào trong 7 ngày liên tiếp. |
| **Decay nhanh** | **-10/tuần** | Áp dụng sau 30 ngày không tương tác — coi như lead đã mất interest. |
| **Reset decay** | Về 0 | Bất kỳ hành vi explicit scoring nào cũng reset bộ đếm decay. |
| **Floor** | Không xuống dưới **implicit_score** | Điểm demographic không bao giờ bị decay — chỉ decay phần explicit. |

### 6.3 Công Thức

```
Effective_Score = Implicit_Score + max(0, Explicit_Score - Decay_Weeks × 5) - Negative_Score
```

Ví dụ: Lead có Implicit = +30, Explicit ban đầu = +40, Negative = 0, không tương tác 3 tuần:
```
Effective_Score = 30 + max(0, 40 - 3×5) - 0 = 30 + 25 = 55 (Hot → Warm)
```

---

## 7. Implementation Trong EspoCRM

### 7.1 Trường Dữ Liệu

Tạo các trường custom trong EspoCRM entity **Lead**:

| Trường | Kiểu | Mô tả |
|--------|------|-------|
| `score` | Int | Tổng điểm hiện tại của lead. Default: 0. |
| `explicitScore` | Int | Điểm từ hành vi. |
| `implicitScore` | Int | Điểm từ demographic fit. |
| `negativeScore` | Int | Điểm trừ (lưu dương, hiển thị âm). |
| `scoreTier` | Enum | `Cold`, `Warm`, `Hot`, `MQL`. |
| `lastActivityDate` | DateTime | Ngày có tương tác gần nhất — dùng cho decay. |
| `decayWeeks` | Int | Số tuần không tương tác (tự động tính). |

### 7.2 Workflow Tự Động

Thiết lập **Workflow** trong EspoCRM Admin:

#### Workflow 1: Cộng Điểm Explicit
- **Trigger**: Lead có activity mới (email opened, link clicked, form submitted).
- **Action**: Cập nhật `explicitScore += <điểm theo bảng 2.2>`, `lastActivityDate = now()`, reset `decayWeeks = 0`.
- **Recalculate**: `score = explicitScore + implicitScore - negativeScore`.

#### Workflow 2: Cập Nhật Score Tier
- **Trigger**: `score` thay đổi.
- **Action**: Cập nhật `scoreTier` theo bảng phân loại (Section 5).
- **Escalation**: Nếu tier chuyển lên `Hot` hoặc `MQL` → trigger notification cho sales team.

#### Workflow 3: Decay Hàng Tuần (Scheduled Job)
- **Schedule**: Chạy mỗi Chủ Nhật 00:00.
- **Condition**: `lastActivityDate < (now - 7 days)`.
- **Action**: `decayWeeks += 1`. `explicitScore = max(0, explicitScore - 5)`. Nếu `decayWeeks > 4` → trừ 10 thay vì 5.
- **Recalculate**: `score = explicitScore + implicitScore - negativeScore`.

#### Workflow 4: Trigger Khi Đạt Ngưỡng
- **Trigger**: `scoreTier` chuyển thành `MQL`.
- **Action**: Tạo **Opportunity** trong EspoCRM, gán cho sales rep. Gửi thông báo qua Zalo/Email cho VyVy. Tạo task "Gọi MQL trong 4h".

### 7.3 Formula Tự Động

Trong EspoCRM, sử dụng Formula Sandbox:

```javascript
// Recalculate score khi có thay đổi
score = explicitScore + implicitScore - negativeScore;

// Xác định score tier
if (score >= 70) {
    scoreTier = 'MQL';
} else if (score >= 50) {
    scoreTier = 'Hot';
} else if (score >= 30) {
    scoreTier = 'Warm';
} else {
    scoreTier = 'Cold';
}
```

---

## 8. Test & Calibrate — Hiệu Chỉnh Mô Hình

### 8.1 Quy Trình Calibration

Mô hình scoring KHÔNG hoàn hảo từ ngày đầu. Cần chạy calibration:

| Bước | Mô tả | Timeline |
|------|-------|----------|
| **1. Chọn mẫu** | Lấy 100 lead cũ đã biết kết quả (converted / not converted). | Ngày 1 |
| **2. Tính score** | Chạy mô hình hiện tại để tính score cho 100 lead đó. | Ngày 1-2 |
| **3. So sánh** | Đối chiếu score vs actual conversion. Lead converted thực tế có score cao không? | Ngày 2-3 |
| **4. Tính precision/recall** | Precision = % lead score cao thực sự convert. Recall = % lead convert bị bỏ sót. | Ngày 3 |
| **5. Điều chỉnh** | Điều chỉnh trọng số nếu có sai lệch lớn. | Ngày 3-4 |
| **6. A/B test** | Chạy song song model cũ vs model mới trong 2 tuần. So sánh conversion rate. | Tuần 1-2 |

### 8.2 Các Chỉ Số Cần Theo Dõi

| Chỉ số | Mục tiêu | Cách tính |
|--------|----------|-----------|
| **MQL → SQL Conversion** | >30% | Số MQL chuyển thành SQL / Tổng MQL. |
| **Cold → Warm Conversion** | >15% | Số Cold lên Warm sau 30 ngày nurturing. |
| **False Positive Rate** | <20% | MQL nhưng không convert thực tế / Tổng MQL. |
| **False Negative Rate** | <10% | Lead convert nhưng score <50. |
| **Time-to-MQL** | <14 ngày | Thời gian trung bình từ lead mới → MQL. |

### 8.3 Điều Chỉnh Trọng Số

Nếu phát hiện sai lệch, điều chỉnh theo nguyên tắc:

- **False Positive cao** → Tăng ngưỡng MQL (lên 80), hoặc giảm điểm 1 số hành vi.
- **False Negative cao** → Giảm ngưỡng MQL (xuống 65), hoặc tăng điểm demographic.
- **Time-to-MQL quá dài** → Tăng điểm cho early-stage actions (tải lead magnet, click email).
- **Cold-to-Warm quá thấp** → Cải thiện nội dung nurturing sequence.

---

## 9. Checklist Triển Khai

Trước khi đưa mô hình vào vận hành chính thức, xác nhận đầy đủ:

### 9.1 Explicit Scoring
- [ ] Đã định nghĩa đầy đủ các hành vi cần chấm điểm?
- [ ] Đã có cơ chế tránh spam (giới hạn điểm tối đa/hành vi, unique click)?
- [ ] Đã tích hợp behavior log từ các kênh (email, website, webinar, form)?
- [ ] Đã test workflow tự động cộng điểm trong EspoCRM?

### 9.2 Implicit Scoring
- [ ] Đã map đầy đủ tiêu chí từ ICP (`icp-persona-design`)?
- [ ] Đã có cơ chế enrichment cho lead thiếu thông tin demographic?
- [ ] Đã test form validation — đảm bảo dữ liệu đầu vào chính xác?
- [ ] Đã cấu hình trường custom trong EspoCRM cho từng tiêu chí?

### 9.3 Negative Scoring
- [ ] Đã có cơ chế phát hiện email bounce, spam report?
- [ ] Đã có logic phát hiện competitor (domain check, IP check)?
- [ ] Đã có quy trình xử lý fake info, unsubscribe, GDPR request?
- [ ] Đã cấu hình alert khi lead bị trừ điểm nặng?

### 9.4 Decay
- [ ] Đã cấu hình Scheduled Job chạy decay hàng tuần?
- [ ] Đã test decay không làm mất implicit score?
- [ ] Đã có cơ chế reset decay khi có tương tác mới?
- [ ] Đã kiểm tra floor score — không âm vô lý?

### 9.5 Calibration
- [ ] Đã chạy test trên 100 lead cũ?
- [ ] Đã so sánh score vs actual conversion?
- [ ] Đã điều chỉnh trọng số dựa trên kết quả?
- [ ] Đã document lại rationale cho mỗi trọng số?

### 9.6 Vận Hành
- [ ] Đã thiết lập trigger tự động khi lead đạt MQL?
- [ ] Đã tích hợp thông báo cho sales team (Zalo, Email)?
- [ ] Đã training VyVy và sales team về cách đọc score và tier?
- [ ] Đã có dashboard theo dõi phân phối lead theo tier?

---

## 10. Tích Hợp Hệ Thống

### 10.1 Input Sources

| Skill / Hệ thống | Dữ liệu cung cấp | Cách tích hợp |
|------------------|-----------------|---------------|
| **icp-persona-design** | Tiêu chí demographic fit, chân dung ICP | Map trực tiếp vào bảng Implicit Scoring (Section 3). |
| **funnel-pipeline-design** | Funnel stages, tiêu chí chuyển stage | Đồng bộ score tier với funnel stage. |
| **Email Marketing (EspoCRM)** | Open, click, bounce, spam, unsubscribe | Webhook từ Email entity → workflow scoring. |
| **Website (Google Analytics / Mixpanel)** | Page view, time on page, pricing visit | Tracking script → ghi vào behavior log của lead. |
| **Landing Page / Form** | Form submission, lead magnet download | Webhook từ form → EspoCRM Lead entity. |
| **Webinar Platform (Zoom/YouTube)** | Attendance, watch time, questions | API/Zapier → cập nhật activity trong EspoCRM. |

### 10.2 Output Destinations

| Skill / Hệ thống | Cách sử dụng score | Trigger |
|------------------|-------------------|---------|
| **lead-qualification** | Quyết định qualify/reject dựa trên score tier. | Score thay đổi → re-evaluate qualification. |
| **VyVy Follow-up** | Priority queue: gọi MQL trước, Hot sau, Warm để automation. | Tier upgrade → gửi task cho VyVy. |
| **Email Nurturing** | Cold → email sequence A, Warm → sequence B, Hot → sequence C. | Score tier quyết định sequence tag. |
| **CRM Dashboard** | Hiển thị lead distribution theo tier, conversion funnel. | Real-time update từ EspoCRM. |
| **Báo cáo Marketing** | Hiệu quả kênh theo MQL generated, cost per MQL. | Weekly report từ EspoCRM data. |

### 10.3 Data Flow Diagram (Ngầm định)

```
[ICP Criteria] ──────────────────────────────────────┐
                                                      ▼
[Landing Page/Form] ──→ [Lead Created] ──→ [Implicit Scoring] ──┐
                                                                  ├──→ [TOTAL SCORE] ──→ [Score Tier]
[Website/Email/Webinar] ──→ [Behavior Log] ──→ [Explicit Scoring] ──┤                              │
                                                                  │                              ▼
[Email Bounce/Spam] ──→ [Negative Events] ──→ [Negative Scoring] ──┘              [Action Router]
                                                                                         │
                                                                    ┌────────────────────┼────────────────────┐
                                                                    ▼                    ▼                    ▼
                                                              [Email Nurturing]   [VyVy Call Task]    [Sales Assignment]
                                                              (Cold/Warm)         (Hot)               (MQL)
```

---

## Metadata & Version Control

| Trường | Giá trị |
|--------|--------|
| **Skill Name** | `lead-scoring` |
| **Version** | `1.0.0-dev` |
| **Author** | NguyenPhuoc (Operations/CRM) |
| **Category** | Operations/CRM |
| **Source** | CUSTOMIZE từ marketingskills/revops (MIT License) |
| **License** | MIT |
| **Created** | 2026-06-18 |
| **Dependencies** | `icp-persona-design`, `funnel-pipeline-design`, `espocrm-operations` |
| **EspoCRM Version** | 8.x+ |
| **Last Calibrated** | Chưa — cần chạy calibration cycle đầu tiên |

---

> **Lưu ý cho Agent**: Đây là phiên bản `1.0.0-dev` — các trọng số và ngưỡng cần được điều chỉnh sau khi chạy calibration trên dữ liệu thực tế. Không áp dụng cứng nhắc; luôn theo dõi conversion metrics và điều chỉnh mỗi quý.
