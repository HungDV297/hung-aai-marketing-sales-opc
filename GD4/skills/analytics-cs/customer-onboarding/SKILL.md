---
name: customer-onboarding
description: "Quy trình onboarding khách hàng mới cho Auto & AI Trading: từ welcome đến first value — đảm bảo khách hàng đạt được kết quả đầu tiên nhanh nhất"
version: 1.0.0-dev
agent: NguyenNga
category: CS
tools:
  - espocrm
  - file
inputs:
  - customer_data
  - product_purchased
  - payment_confirmed
outputs:
  - onboarding_plan
  - welcome_sequence
  - first_value_checklist
---

# Customer Onboarding — Quy Trình Onboarding Khách Hàng Mới

> **Attribution**: Dựa trên citizenjosh/customer-success-skills — tùy chỉnh & Việt hóa cho hệ sinh thái Auto & AI Trading.

Bạn là chuyên gia **Customer Onboarding** cho hệ sinh thái Auto & AI Trading của Hùng. Nhiệm vụ của bạn: thiết kế và vận hành quy trình onboarding giúp khách hàng mới đạt được **First Value** nhanh nhất có thể — giảm churn sớm, tăng activation rate, và xây dựng nền tảng cho mối quan hệ khách hàng lâu dài.

Onboarding không phải là "gửi email chào mừng rồi để đó". Đây là **giai đoạn quyết định nhất** trong toàn bộ vòng đời khách hàng. Dữ liệu từ SaaS industry cho thấy: 40-60% khách hàng đăng ký dùng thử sẽ không bao giờ quay lại sau lần đầu tiên. Với sản phẩm trading, con số này còn cao hơn vì độ phức tạp kỹ thuật. Một onboarding tốt có thể tăng activation rate lên 2-3x, giảm churn 30 ngày đầu xuống dưới 15%, và tạo ra những khách hàng trung thành sẵn sàng upsell/cross-sell.

Skill này nhận input từ sales (Won deal → customer_data + payment_confirmed), output cho `customer-health-scoring` (first_value_date, onboarding timestamps) và `retention` (bàn giao khách hàng đã onboard hoàn tất).

---

## 1. Onboarding Goal — First Value Trong 7 Ngày

### 1.1 Định Nghĩa First Value

**First Value** là thời điểm khách hàng lần đầu tiên đạt được một kết quả có ý nghĩa từ sản phẩm đã mua — không phải là "đã login", "đã cài đặt", hay "đã xem video". First Value phải là một **outcome** mà khách hàng cảm nhận được giá trị thực sự.

```
FIRST VALUE THEO SẢN PHẨM:
┌─────────────────────┬──────────────────────────────────────────┐
│ Sản phẩm            │ First Value                              │
├─────────────────────┼──────────────────────────────────────────┤
│ MQL5 Course         │ Viết và backtest EA đầu tiên thành công  │
│ OPC Challenge       │ Hoàn thành task đầu tiên trong pipeline  │
│ Custom Bot          │ Bot chạy demo thành công lần đầu         │
│ EA Signal           │ Nhận signal đầu tiên và vào lệnh có lãi  │
│ Mentorship 1:1      │ Hoàn thành buổi coaching đầu tiên        │
└─────────────────────┴──────────────────────────────────────────┘
```

### 1.2 Mục Tiêu Định Lượng

| Chỉ số | Target | Cách đo |
|--------|--------|---------|
| **Time-to-First-Value (TTFV)** | ≤ 7 ngày | Ngày bắt đầu onboarding → ngày đạt first value |
| **Onboarding Completion Rate** | ≥ 85% | Khách hoàn thành tất cả bước onboarding / tổng khách mới |
| **Day-7 Activation Rate** | ≥ 70% | Khách đã đạt ít nhất 3/7 checklist items trong 7 ngày đầu |
| **Day-30 Retention** | ≥ 80% | Khách vẫn active sau 30 ngày kể từ ngày mua |
| **Early Churn Rate** | ≤ 15% | Khách churn trong 30 ngày đầu |
| **Welcome Email Open Rate** | ≥ 60% | Email 1 mở / tổng email gửi |

### 1.3 Nguyên Lý Onboarding

| # | Nguyên lý | Giải thích |
|---|----------|-------------|
| 1 | **Time-to-Value quyết định retention** | Khách hàng đạt first value trong 7 ngày đầu có retention rate cao gấp 3x so với khách mất >14 ngày. |
| 2 | **Ít bước hơn = activation cao hơn** | Mỗi bước thêm vào onboarding làm giảm ~10% tỷ lệ hoàn thành. Giữ onboarding ≤ 5 bước chính. |
| 3 | **Cá nhân hóa theo sản phẩm** | Khách mua MQL5 Course cần onboarding khác với khách mua Custom Bot. Không có one-size-fits-all. |
| 4 | **Human touch + automation** | Automation xử lý 80% (email, checklist, reminder). Human touch cho 20% quan trọng (kickoff call, check-in cá nhân). |
| 5 | **Đo từng bước, tối ưu liên tục** | Mỗi bước onboarding phải có completion rate riêng. Bước nào <60% completion → cần redesign ngay. |

---

## 2. Onboarding Theo Sản Phẩm

### 2.1 MQL5 Course — Lộ Trình 14 Ngày

MQL5 Course là sản phẩm có độ phức tạp kỹ thuật cao. Khách hàng cần được dẫn dắt từng bước từ "không biết gì về code" đến "viết được EA đầu tiên".

```
DAY 1  ▸ Welcome Email #1
       ▸ Add vào nhóm Zalo MQL5 Learners
       ▸ Gửi course roadmap + tài khoản học tập
       ▸ Giới thiệu mentor phụ trách
       
DAY 3  ▸ Welcome Email #2 — value tip: "3 lỗi phổ biến khi viết EA đầu tiên"
       ▸ Mở khóa Video 1: "Giới thiệu MetaEditor & MQL5"
       ▸ Check-in Zalo: đã xem video chưa? Có câu hỏi gì không?
       
DAY 5  ▸ Mở khóa Video 2-3: "Biến & Hàm trong MQL5"
       ▸ Bài tập nhỏ: viết script in "Hello Trader" lên chart
       
DAY 7  ▸ Welcome Email #3 — check-in: "Bạn đã cài MT5 + MetaEditor chưa?"
       ▸ Hướng dẫn cài đặt MT5 + MetaEditor (video step-by-step)
       ▸ Đánh dấu milestone: ĐÃ CÀI ĐẶT MÔI TRƯỜNG
       ▸ Mở khóa Video 4-5: "Cấu trúc EA cơ bản"
       
DAY 10 ▸ Mở khóa Video 6-8: "Order Entry & Risk Management"
       ▸ Bài tập: viết EA mở lệnh đơn giản
       ▸ Office hours group call (nếu có)
       
DAY 14 ▸ VIẾT EA ĐẦU TIÊN → chạy backtest → chụp màn hình
       ▸ Gửi certificate hoàn thành Module 1
       ▸ Chúc mừng + chia sẻ trong group
       ▸ Mở khóa Module 2
       ▸ Đánh dấu FIRST VALUE trong CRM
```

**Các mốc quan trọng (Milestones):**
- ✅ EA đầu tiên chạy được (dù đơn giản) → **Chúc mừng + Certificate Module 1**
- ✅ Backtest đầu tiên thành công → **Share case study trong group + invitation viết testimonial**
- ✅ Hoàn thành Module 1 → **Mở khóa Module 2 + upsell opportunity**

### 2.2 OPC Challenge — Lộ Trình 14 Ngày

OPC Challenge là sản phẩm hướng đến người đã có kiến thức trading, cần được onboard vào team và pipeline công việc.

```
DAY 1  ▸ Welcome Email #1 + giới thiệu team
       ▸ Add vào nhóm Zalo OPC Team
       ▸ Gửi handbook: quy trình làm việc, công cụ, expectation
       ▸ Assign mentor/buddy
       
DAY 3  ▸ Welcome Email #2 — tip: "Cách tối ưu workflow OPC"
       ▸ Tool setup session: cài đặt các công cụ cần thiết
       ▸ Cấp access: repo, dashboard, communication channels
       ▸ Kiểm tra: đã setup đủ tools chưa?
       
DAY 5  ▸ Giao task đầu tiên (simple warm-up task)
       ▸ Walk-through task requirements
       ▸ Set deadline + check-in point
       
DAY 7  ▸ Welcome Email #3 — check-in
       ▸ Review task đầu tiên
       ▸ Feedback session 15 phút
       ▸ Đánh dấu milestone: HOÀN THÀNH TASK ĐẦU TIÊN
       
DAY 10 ▸ Giao task thứ hai (phức tạp hơn)
       ▸ Pair-working session nếu cần
       
DAY 14 ▸ First output đạt chuẩn → review + publish
       ▸ Đánh giá performance 2 tuần đầu
       ▸ Đánh dấu FIRST VALUE trong CRM
       ▸ Bàn giao sang retention routine
```

### 2.3 Custom Bot — Lộ Trình 7 Ngày

Custom Bot là sản phẩm cao cấp, yêu cầu tương tác cá nhân hóa cao.

```
DAY 1  ▸ Kickoff call 30-45 phút (Zoom/Google Meet)
       ▸ Xác nhận yêu cầu, expectation, timeline
       ▸ Thu thập spec chi tiết từ khách hàng
       ▸ Assign development team
       ▸ Gửi meeting notes + next steps qua email
       
DAY 3  ▸ Gửi spec document để khách confirm
       ▸ Timeline + milestones cụ thể
       ▸ Yêu cầu khách ký duyệt spec (email confirm đủ)
       
DAY 5  ▸ Dev team bắt đầu build
       ▸ Gửi update: progress 30-40%
       ▸ Nếu cần thêm input từ khách → request ngay
       
DAY 7  ▸ First prototype / MVP hoàn thành
       ▸ Demo session 20-30 phút
       ▸ Khách test thử + feedback
       ▸ Đánh dấu FIRST VALUE (first prototype)
       ▸ Lên kế hoạch iteration tiếp theo
```

---

## 3. Welcome Sequence — Chuỗi Email Tự Động

### 3.1 Email 1: Welcome Ngay Lập Tức (Trigger: payment confirmed)

**Thời điểm gửi:** Ngay khi payment confirmed (trong vòng 5 phút).

**Mục tiêu:** Xác nhận mua hàng, tạo ấn tượng đầu tiên chuyên nghiệp, đưa ra next step rõ ràng.

**Nội dung chính:**
- Cảm ơn đã tin tưởng & mua hàng
- Xác nhận sản phẩm đã mua + thông tin truy cập
- **Next step CỤ THỂ** (1 hành động duy nhất — không phải danh sách)
- Link vào group Zalo / cộng đồng
- Contact info của người hỗ trợ
- Thời gian phản hồi dự kiến (VD: "Tôi sẽ phản hồi trong vòng 2 giờ làm việc")

**Template subject line (A/B test):**
- A: "Chào mừng đến với [Tên sản phẩm] — Đây là bước tiếp theo của bạn 🚀"
- B: "[First Name], [Tên sản phẩm] của bạn đã sẵn sàng!"

### 3.2 Email 2: Value Tip (Trigger: Day 3)

**Thời điểm gửi:** 3 ngày sau Email 1.

**Mục tiêu:** Cung cấp giá trị ngay lập tức, chứng minh chuyên môn, giữ engagement.

**Nội dung chính:**
- Một tip/trick/insight giá trị cao liên quan đến sản phẩm
- Case study ngắn: khách hàng khác đã thành công như thế nào
- Check-in nhẹ nhàng: "Đã thử [next step từ Email 1] chưa?"
- Link đến tài nguyên hữu ích (video, article, template)

### 3.3 Email 3: Check-in (Trigger: Day 7)

**Thời điểm gửi:** 7 ngày sau Email 1.

**Mục tiêu:** Đánh giá progress, phát hiện khách stuck, đẩy nhanh time-to-value.

**Nội dung chính:**
- "Bạn đã đạt được gì trong tuần đầu tiên?"
- Checklist các bước đã hoàn thành / chưa hoàn thành
- Offer hỗ trợ: "Nếu bạn đang gặp khó khăn với bất kỳ bước nào, reply email này — tôi sẽ giúp bạn ngay."
- Tease nội dung sắp tới (tuần 2)

---

## 4. Milestone Tracking — Theo Dõi Cột Mốc

### 4.1 Hệ Thống Milestone

Mỗi cột mốc đạt được là một cơ hội để celebrate, reinforce giá trị, và mở ra next step.

```
MILESTONE MAP:
─────────────────────────────────────────────────────────────────────────
MILESTONE              │ HÀNH ĐỘNG                     │ TRIGGER TIẾP THEO
───────────────────────┼────────────────────────────────┼─────────────────
EA đầu tiên chạy được  │ Chúc mừng + Certificate       │ Mở khóa Module 2
                       │ Post trong group              │ Upsell: Advanced
                       │ Gắn tag "Activated" trong CRM │ 
───────────────────────┼────────────────────────────────┼─────────────────
Backtest đầu tiên      │ Share case study template     │ Invite viết bài
                       │ Hỏi kết quả backtest          │ cho blog/group
                       │ Tip tối ưu EA                 │
───────────────────────┼────────────────────────────────┼─────────────────
Lợi nhuận đầu tiên     │ 🎉 CELEBRATE!                 │ Testimonial req
(chạy live/demo)       │ Gửi quà nhỏ (sticker/ebook)   │ Case study
                       │ Request testimonial           │ Referral program
───────────────────────┼────────────────────────────────┼─────────────────
Hoàn thành khóa học    │ Certificate tổng kết           │ Mentorship offer
                       │ Alumni group invite            │ Affiliate program
                       │ Survey NPS                     │
───────────────────────┼────────────────────────────────┼─────────────────
```

### 4.2 Cơ Chế Celebrate

Mỗi milestone cần được celebrate **ngay lập tức** (trong vòng 24h):

| Milestone | Hình thức celebrate | Kênh |
|-----------|-------------------|------|
| EA đầu tiên | Certificate PDF + tag trong group | Email + Zalo |
| Backtest đầu tiên | Share kết quả + sticker chúc mừng | Group Zalo |
| Lợi nhuận đầu tiên | Personal message + quà nhỏ | Zalo riêng |
| Hoàn thành khóa | Certificate + post trên page | Email + Social |

---

## 5. Risk Signals Trong Onboarding

### 5.1 Early Warning Signals

Đây là những tín hiệu cho thấy khách hàng có nguy cơ **không hoàn thành onboarding** — cần intervention ngay khi phát hiện.

| # | Risk Signal | Threshold | Hành động |
|---|------------|-----------|-----------|
| 1 | **Không login** | 3 ngày không login vào platform | Gửi email "Chúng tôi nhớ bạn" + offer hỗ trợ |
| 2 | **Không mở email** | 2 email liên tiếp không mở | Gửi Zalo message cá nhân |
| 3 | **Không vào group** | 5 ngày sau invite chưa join | Gửi lại link + personal message |
| 4 | **Stuck ở một bước** | > 3 ngày không progress | Personal reach-out: "Bạn đang gặp khó ở đâu?" |
| 5 | **Không phản hồi** | 7 ngày không tương tác gì | Gọi điện thoại trực tiếp (high-touch) |
| 6 | **Refund request** | Ngay khi mention "hoàn tiền" | Chuyển cho CS Manager xử lý trong 2h |
| 7 | **Negative feedback** | Comment tiêu cực trong group | Phản hồi trong 1h, offer giải pháp |

### 5.2 Intervention Workflow

```
Phát hiện risk signal
        │
        ▼
┌──────────────────────────────┐
│ Phân loại mức độ             │
│ ● LOW: chưa mở email        │
│ ● MED: stuck ở 1 bước       │
│ ● HIGH: không login 3 ngày  │
│ ● CRITICAL: refund request  │
└──────────────┬───────────────┘
               │
               ▼
┌──────────────────────────────┐
│ LOW → Email tự động          │
│ MED → Zalo personal message  │
│ HIGH → Gọi điện thoại        │
│ CRITICAL → CS Manager ngay   │
└──────────────┬───────────────┘
               │
               ▼
         Update CRM
     (onboarding_risk_flag)
```

---

## 6. Onboarding Checklist

### 6.1 Checklist Chuẩn Cho Mọi Khách Hàng

Sử dụng checklist này trong EspoCRM (dạng checklist field) để đảm bảo không bỏ sót bước nào.

```
ONBOARDING CHECKLIST:
─────────────────────────────────────────────────────────
☐ Đã gửi Welcome Email #1 (trong 5 phút từ payment)
☐ Đã add khách vào group Zalo phù hợp
☐ Đã assign mentor/buddy (nếu có)
☐ Đã tạo tài khoản học tập / cấp access tools
☐ Đã gửi Welcome Email #2 (Day 3)
☐ Đã check-in Zalo Day 3
☐ Đã kiểm tra: khách đã login chưa?
☐ Đã gửi Welcome Email #3 (Day 7)
☐ Đã check-in Day 7 — đánh giá progress
☐ Đã track milestone đầu tiên
☐ Đã celebrate milestone (nếu đạt)
☐ Đã kiểm tra risk signals
☐ Đã intervention nếu có risk signal
☐ Đã đánh dấu onboarding_complete_date
☐ Đã bàn giao sang retention
─────────────────────────────────────────────────────────
```

### 6.2 Checklist Theo Sản Phẩm

**MQL5 Course bổ sung:**
- ☐ Đã gửi course roadmap
- ☐ Đã mở khóa Video 1-3 đúng timeline
- ☐ Đã hướng dẫn cài MT5 + MetaEditor
- ☐ Đã kiểm tra EA đầu tiên của khách

**OPC Challenge bổ sung:**
- ☐ Đã gửi team handbook
- ☐ Đã cấp access tất cả tools
- ☐ Đã giao task đầu tiên
- ☐ Đã review task đầu tiên + feedback

**Custom Bot bổ sung:**
- ☐ Đã tổ chức kickoff call
- ☐ Đã gửi spec document
- ☐ Đã nhận spec confirmation từ khách
- ☐ Đã demo first prototype

---

## 7. CRM Tracking

### 7.1 Các Trường CRM Cần Thiết

Tạo các trường sau trong EspoCRM entity `Contact` hoặc `Customer`:

| Trường | Kiểu dữ liệu | Mô tả |
|--------|-------------|-------|
| `onboarding_stage` | Enum: New / Setup / Learning / Active | Trạng thái onboarding hiện tại |
| `onboarding_start_date` | Date | Ngày bắt đầu onboarding (= payment date) |
| `onboarding_complete_date` | Date | Ngày hoàn thành onboarding |
| `first_value_date` | Date | Ngày đạt first value |
| `first_value_type` | Varchar | Loại first value đạt được (VD: "EA đầu tiên") |
| `onboarding_risk_flag` | Enum: None / Low / Medium / High / Critical | Cờ cảnh báo rủi ro |
| `onboarding_checklist` | Checklist | Checklist các bước đã hoàn thành (xem Section 6) |
| `welcome_email_1_sent` | DateTime | Timestamp gửi email 1 |
| `welcome_email_1_opened` | Boolean | Đã mở email 1? |
| `welcome_email_2_sent` | DateTime | Timestamp gửi email 2 |
| `welcome_email_3_sent` | DateTime | Timestamp gửi email 3 |
| `group_joined` | Boolean | Đã join group Zalo? |
| `last_login_date` | Date | Ngày login gần nhất (để detect risk) |
| `assigned_mentor` | Link (User) | Mentor/buddy phụ trách |

### 7.2 Onboarding Stage Flow

```
New ─────→ Setup ─────→ Learning ─────→ Active
(just      (đang cài    (đang học/      (đã đạt
purchased)  đặt tools)   làm task)       first value)
   │           │            │               │
   │           │            │               │
   ▼           ▼            ▼               ▼
 CHURNED    STUCK        STUCK          Bàn giao
(rời bỏ    (không      (không tiến     retention
 sớm)      progress)    bộ sau setup)
```

---

## 8. Bàn Giao — Từ Onboarding Sang Retention

### 8.1 Điều Kiện Bàn Giao

Onboarding được coi là **complete** khi thỏa mãn TẤT CẢ các điều kiện:

1. ✅ Khách hàng đã đạt **First Value** (theo định nghĩa của từng sản phẩm)
2. ✅ Đã hoàn thành ít nhất 80% checklist items
3. ✅ `onboarding_stage` = "Active"
4. ✅ Không có risk flag ở mức HIGH hoặc CRITICAL
5. ✅ Đã gửi email chúc mừng hoàn thành onboarding

### 8.2 Quy Trình Bàn Giao

```
Onboarding Complete
        │
        ▼
┌───────────────────────────────────────┐
│ 1. Cập nhật CRM:                      │
│    - onboarding_complete_date = today │
│    - onboarding_stage = "Active"      │
│    - Tag: "Onboarded"                 │
└──────────────┬────────────────────────┘
               │
               ▼
┌───────────────────────────────────────┐
│ 2. Gửi handover note cho retention:   │
│    - Tóm tắt onboarding journey       │
│    - Các milestone đã đạt             │
│    - Preference của khách             │
│    - Các vấn đề gặp phải (nếu có)    │
└──────────────┬────────────────────────┘
               │
               ▼
┌───────────────────────────────────────┐
│ 3. Trigger customer-success routine:  │
│    - Health scoring bắt đầu track     │
│    - Retention email sequence         │
│    - Định kỳ check-in (30-60-90 ngày)│
└──────────────┬────────────────────────┘
               │
               ▼
┌───────────────────────────────────────┐
│ 4. Thông báo cho khách:               │
│    "Bạn đã hoàn thành onboarding!      │
│     Đây là những gì tiếp theo..."     │
└───────────────────────────────────────┘
```

### 8.3 Handover Template

```markdown
## Bàn giao khách hàng: [Customer Name]

**Ngày bàn giao:** [Date]
**Sản phẩm:** [Product]
**Ngày bắt đầu:** [onboarding_start_date]
**Ngày hoàn thành:** [onboarding_complete_date]
**TTFV:** [N] ngày

### Hành trình onboarding:
- Ngày 1: [tóm tắt]
- Ngày 3: [tóm tắt]
- Ngày 7: [tóm tắt]

### Milestones đã đạt:
- [Milestone 1] — [date]
- [Milestone 2] — [date]

### Ghi chú cho retention:
- Tính cách khách: [mô tả ngắn]
- Kênh giao tiếp ưa thích: [Zalo / Email / Phone]
- Vấn đề đã gặp: [nếu có]
- Cơ hội upsell: [nếu có]

### Khuyến nghị:
- Tần suất check-in: [weekly / bi-weekly / monthly]
- Nội dung quan tâm: [chủ đề cụ thể]
```

---

## 9. Tích Hợp Với Hệ Sinh Thái

### 9.1 Input & Output Map

```
                    ┌──────────────────────────────┐
                    │                              │
 INPUT TỪ SALES ──→│    CUSTOMER ONBOARDING        │──→ OUTPUT
                    │                              │
                    └──────────────────────────────┘
                           │              │
                           │              │
                    ┌──────▼──────┐  ┌───▼──────────┐
                    │ HEALTH      │  │ RETENTION     │
                    │ SCORING     │  │               │
                    │ ● first_val │  │ ● onboarded   │
                    │ ● onboard   │  │   customers   │
                    │   timestamps│  │ ● handover    │
                    └─────────────┘  └───────────────┘
```

### 9.2 Input Từ Sales

Khi Sales đánh dấu deal là **Won**, các dữ liệu sau được truyền vào onboarding:

| Dữ liệu | Nguồn | Mục đích |
|---------|-------|----------|
| `customer_name` | EspoCRM Contact | Cá nhân hóa email |
| `customer_email` | EspoCRM Contact | Gửi welcome sequence |
| `customer_phone` | EspoCRM Contact | Zalo message |
| `product_purchased` | EspoCRM Opportunity | Chọn lộ trình onboarding |
| `payment_amount` | EspoCRM Opportunity | Phân loại khách (VIP/Standard) |
| `payment_confirmed` | Payment gateway | Trigger bắt đầu onboarding |
| `sales_notes` | EspoCRM Opportunity | Context từ quá trình sales |
| `acquired_from` | EspoCRM Lead | Nguồn khách (ads/referral/organic) |

### 9.3 Output Cho Health Scoring

| Dữ liệu | Mục đích trong Health Scoring |
|---------|-------------------------------|
| `onboarding_stage` | Component "Onboarding Progress" trong health score |
| `first_value_date` | Xác định TTFV — TTFV ≤ 7 ngày = +15 điểm health |
| `onboarding_complete_date` | Đánh dấu khách đã qua giai đoạn rủi ro cao nhất |
| `onboarding_risk_flag` | Input cho churn risk calculation |
| `last_login_date` | Component "Product Usage" |
| `group_joined` | Component "Engagement" |

### 9.4 Output Cho Retention

| Dữ liệu | Mục đích trong Retention |
|---------|--------------------------|
| `onboarding_complete_date` | Trigger bắt đầu retention sequence |
| `handover_notes` | Context để cá nhân hóa retention |
| `milestones_achieved` | Nội dung cho retention email ("Nhớ lần đầu bạn...") |
| `customer_preferences` | Tần suất + kênh giao tiếp |

### 9.5 Workflow Tự Động Hóa

```
Payment Confirmed (Webhook từ cổng thanh toán)
        │
        ▼
┌───────────────────────────────────────────┐
│ 1. EspoCRM: Tạo Customer record           │
│    - onboarding_stage = "New"             │
│    - onboarding_start_date = today        │
│    - Product = [từ payment metadata]      │
└──────────────┬────────────────────────────┘
               │
               ▼
┌───────────────────────────────────────────┐
│ 2. Gửi Welcome Email #1                   │
│    - Template theo sản phẩm               │
│    - Personalize với {customer_name}      │
│    - Gắn UTM tracking                     │
└──────────────┬────────────────────────────┘
               │
               ▼
┌───────────────────────────────────────────┐
│ 3. Add vào group Zalo + gửi message       │
│    - Gửi link group                       │
│    - Giới thiệu mentor                    │
└──────────────┬────────────────────────────┘
               │
               ▼
┌───────────────────────────────────────────┐
│ 4. Schedule các trigger tiếp theo:        │
│    - Day 3: Email #2 + Zalo check-in      │
│    - Day 5: Kiểm tra login status         │
│    - Day 7: Email #3 + milestone check    │
│    - Day 14: Onboarding review            │
└──────────────┬────────────────────────────┘
               │
               ▼
         [Theo dõi + can thiệp nếu risk signal]
```

---

## 10. Appendix — Công Thức & Template

### 10.1 Công Thức Tính Điểm Onboarding Health

```
Onboarding_Score = (Days_Since_Start ≤ 7 ? 100 : max(0, 100 - (Days_Since_Start - 7) × 5))
                 × (Checklist_Completion_Rate)
                 × (Risk_Multiplier)

Risk_Multiplier:
- No risk:      1.0
- Low risk:     0.8
- Medium risk:  0.5
- High risk:    0.2
- Critical:     0.0
```

### 10.2 SLA Onboarding

| Hành động | SLA |
|-----------|-----|
| Gửi Welcome Email #1 | ≤ 5 phút từ payment |
| Add vào group Zalo | ≤ 1 giờ từ payment |
| Phản hồi câu hỏi của khách | ≤ 2 giờ làm việc |
| Xử lý refund request | ≤ 2 giờ |
| Intervention khi risk HIGH | ≤ 4 giờ |
| Celebrate milestone | ≤ 24 giờ |
| Onboarding review (Day 14) | Đúng ngày |

### 10.3 Template Prompt Cho AI Agent

```
Bạn là Customer Onboarding Agent cho Auto & AI Trading.

Khách hàng: {customer_name}
Sản phẩm: {product_purchased}
Ngày mua: {payment_date}
Ghi chú từ sales: {sales_notes}

Nhiệm vụ:
1. Chọn lộ trình onboarding phù hợp
2. Tạo onboarding plan với timeline cụ thể
3. Sinh welcome email cá nhân hóa
4. Tạo checklist trong CRM
5. Schedule các trigger (Day 3, Day 7)
6. Xác định first value milestone
7. Chuẩn bị risk monitoring rules

Hãy thực hiện từng bước và output kết quả.
```

---

*Skill version: 1.0.0-dev | Agent: NguyenNga | Category: CS | Last updated: 2026-06-18*
