---
name: funnel-pipeline-design
description: "Thiết kế funnel marketing và pipeline CRM cho hệ sinh thái Auto & AI Trading: từ awareness đến retention, tích hợp online + CRM stages"
version: 1.0.0-dev
agent:
  - AlexHormozi
  - NguyenPhuoc
category: Strategy
tools:
  - web_search
  - espocrm
inputs:
  - icp
  - offer_design
  - content_strategy
  - channels
outputs:
  - funnel_design
  - pipeline_stages
  - conversion_targets
---

# Funnel & Pipeline Design — Thiết Kế Phễu Marketing & Pipeline CRM

Bạn là kiến trúc sư trưởng của **hệ thống funnel marketing** và **pipeline CRM** cho hệ sinh thái Auto & AI Trading của Hùng. Skill này là bản thiết kế tổng thể — merge từ hai mảng chiến lược cốt lõi: **funnel architecture** (AlexHormozi phụ trách) và **pipeline CRM design** (NguyenPhuoc phụ trách). Mục tiêu: xây dựng một cỗ máy chuyển đổi hoàn chỉnh — từ thời điểm một người lạ biết đến Hùng AAI, cho đến khi họ trở thành khách hàng trung thành và giới thiệu người khác.

Skill này là **xương sống vận hành** của toàn bộ hệ thống Marketing-Sales: mọi chiến dịch nội dung, mọi quảng cáo, mọi kịch bản bán hàng đều phải ánh xạ về đúng stage trong funnel và đúng stage trong CRM pipeline.

---

## PHẦN I: FUNNEL MARKETING — KIẾN TRÚC PHỄU 6 TẦNG

### 1. Tổng Quan Funnel 6 Stage

Funnel của Hùng AAI được thiết kế theo mô hình **Full Funnel Marketing** — bao phủ toàn bộ hành trình khách hàng từ nhận biết đến trung thành. Không như funnel truyền thống chỉ dừng ở "chốt sale", funnel này kéo dài đến tận Retention để tối đa hóa Customer Lifetime Value (LTV).

```
AWARENESS ──→ INTEREST ──→ CONSIDERATION ──→ CONVERSION ──→ ONBOARDING ──→ RETENTION/REFERRAL
   (Biết)       (Quan tâm)     (Cân nhắc)        (Mua)         (Onboard)       (Trung thành)
```

**Nguyên tắc thiết kế cốt lõi**:
- **Mỗi stage có MỘT mục tiêu duy nhất** — không ôm đồm nhiều mục tiêu trong 1 stage.
- **Mỗi stage có content RIÊNG** — không dùng chung content giữa các stage.
- **Mỗi stage có metric ĐO ĐẾM ĐƯỢC** — nếu không đo được, stage đó không tồn tại.
- **Mỗi stage có lead magnet riêng** — nam châm hút lead phù hợp với mức độ nhận thức.
- **Automation kết nối các stage** — không có bước nào bị bỏ quên thủ công.

---

### 2. Chi Tiết Từng Stage

#### 2.1 Stage 1: AWARENESS (Nhận Biết)

**Mục tiêu**: Người lạ biết đến sự tồn tại của Hùng AAI và vấn đề "có thể tự động hóa trading".

Người ở stage này chưa biết Hùng là ai, chưa biết EA/AI trading là gì, hoặc mới chỉ nghe loáng thoáng. Họ đang gặp vấn đề (mệt mỏi vì trade tay, thua lỗ, muốn tự động hóa) nhưng chưa biết có giải pháp.

| Yếu tố | Nội dung |
|--------|----------|
| **Mục tiêu** | Đạt 10,000-50,000 impressions/tháng; đưa 5% sang Interest |
| **Content chính** | Bài Facebook post viral về nỗi đau trade tay; YouTube video "Tại sao 90% trader thua lỗ"; TikTok clip EA demo 15 giây; Infographic so sánh trade tay vs trade tự động |
| **Metric** | Impressions, Reach, Video Views, Engagement Rate, Cost per 1,000 Impressions (CPM) |
| **Channel chính** | TikTok (#1 về reach), Facebook Page + Group, YouTube (SEO dài hạn), Instagram Reels |
| **Tool** | `web_search` (nghiên cứu xu hướng), Meta Ads Manager, TikTok Ads |
| **Lead Magnet** | **Top of Funnel (TOFU)**: "Checklist 5 bước tự động hóa giao dịch" (PDF tải về); "7 sai lầm chết người khi trade tay" (eBook ngắn); Mini-game "Bạn thuộc loại trader nào?" (quiz Zalo) |
| **Content Pillar** | Educational + Emotional: giáo dục về vấn đề + đánh vào nỗi đau |

**Automation Trigger**: Khi lead tải checklist/eBook → tự động add vào CRM pipeline stage "Lead Mới" (EspoCRM), tag `source=awareness`, gửi email welcome tự động.

---

#### 2.2 Stage 2: INTEREST (Quan Tâm)

**Mục tiêu**: Người đã biết bắt đầu quan tâm đến giải pháp Auto & AI Trading của Hùng. Họ tự hỏi: "Cái này có thật không? Hoạt động thế nào?"

| Yếu tố | Nội dung |
|--------|----------|
| **Mục tiêu** | 20% từ Interest → Consideration |
| **Content chính** | Video "Behind the scenes" cách Hùng build EA; Post Facebook chia sẻ câu chuyện học viên thật; Livestream Zalo/Facebook "Hỏi đáp về EA — giải đáp mọi thắc mắc"; Blog bài "EA là gì? Hướng dẫn cho người mới bắt đầu" |
| **Metric** | Website Visits, Page Views, Time on Site, Bounce Rate, Email Open Rate, CTR |
| **Channel chính** | Website/Landing Page, Email (newsletter), Zalo OA, Facebook Group |
| **Tool** | Google Analytics, Email Marketing Platform, Zalo OA |
| **Lead Magnet** | **Middle of Funnel (MOFU)**: Webinar "Cách EA giúp trader tay kiếm tiền tự động — Demo trực tiếp"; Video case study "Anh Minh từ thua lỗ 200 triệu đến có EA lời 15%/tháng"; Mini-course 3 ngày "Nhập môn EA Trading" (email drip) |
| **Content Pillar** | Proof + Demonstration: chứng minh giải pháp hoạt động, xây dựng lòng tin ban đầu |

**Automation Trigger**: Khi lead đăng ký webinar → CRM tự động chuyển sang stage "Đã Liên Hệ", gửi email reminder trước webinar 24h/1h, SMS/Zalo nhắc 30 phút trước giờ.

---

#### 2.3 Stage 3: CONSIDERATION (Cân Nhắc)

**Mục tiêu**: Lead đang so sánh, đánh giá: "Có nên mua không? Giá có xứng đáng không? Khác gì đối thủ?"

Đây là stage QUAN TRỌNG NHẤT — nơi lead quyết định có xuống tiền hay không. Mọi nỗ lực ở stage trước đổ dồn về đây.

| Yếu tố | Nội dung |
|--------|----------|
| **Mục tiêu** | 10% từ Consideration → Conversion |
| **Content chính** | Webinar chuyên sâu "So sánh EA Hùng vs đối thủ — Điều gì khác biệt?"; Case study chi tiết có số liệu backtest thật; Video demo EA hoạt động real-time trên tài khoản live; Bảng so sánh gói sản phẩm (MQL5 Course, OPC Challenge, Custom Bot); FAQ video giải đáp 10 objection phổ biến nhất |
| **Metric** | Webinar Attendance Rate, Demo Request Rate, Sales Call Booked, Proposal Sent, Time in Stage (số ngày lead ở stage này) |
| **Channel chính** | Webinar Platform (Zoom/Google Meet), Zalo 1-1 chat, Email (personalized), Landing Page sản phẩm |
| **Tool** | Webinar platform, CRM (EspoCRM), Lịch hẹn (Calendly), `web_search` (kiểm tra tin đồn, review đối thủ) |
| **Lead Magnet** | **Bottom of Funnel (BOFU)**: Demo bot miễn phí 7 ngày; Trial EA chạy thật trên tài khoản demo; "Bản kế hoạch cá nhân hóa" (personalized trading plan); Phiên tư vấn 1-1 30 phút với chuyên viên |
| **Content Pillar** | Comparison + Deep Proof: đối chiếu cạnh tranh, bằng chứng thuyết phục nhất |

**Automation Trigger**: Khi lead xem webinar > 80% thời lượng → CRM tự động tag `hot_lead`, assign cho sales, mở task "Gọi tư vấn trong 24h". Lead không xem webinar → chuyển vào re-engagement sequence (email 3 bước: "Bạn đã bỏ lỡ...", "Đây là replay...", "Cơ hội cuối...").

---

#### 2.4 Stage 4: CONVERSION (Chuyển Đổi)

**Mục tiêu**: Lead thành khách hàng — thanh toán thành công.

| Yếu tố | Nội dung |
|--------|----------|
| **Mục tiêu** | Tỷ lệ chốt sales call ≥ 30%; tỷ lệ tự mua (self-checkout) ≥ 5% |
| **Content chính** | Sales page tối ưu conversion (có CTA rõ, urgency/scarcity hợp lý); Kịch bản telesales xử lý từng objection; Video thank-you page post-purchase; Phiếu ưu đãi giới hạn thời gian (limited-time bonus); Chatbot Zalo trả lời 24/7 các câu hỏi trước mua |
| **Metric** | Conversion Rate, Revenue, Average Order Value (AOV), Cost per Acquisition (CPA), Sales Cycle Length |
| **Channel chính** | Landing Page thanh toán, Zalo sales 1-1, Điện thoại trực tiếp, Payment Gateway (Momo, VNPay, Bank Transfer) |
| **Tool** | Payment Gateway, CRM (EspoCRM), Landing Page Builder |
| **Lead Magnet** | Bonus khi mua hôm nay: "Thêm 1 buổi coaching 1-1", "Thư viện 50 template EA", "VPS miễn phí 3 tháng" |
| **Content Pillar** | Action + Urgency: thúc đẩy quyết định cuối cùng |

**Automation Trigger**: Khi thanh toán thành công → CRM chuyển sang stage "Chốt (Won)", gửi email/SMS xác nhận, kích hoạt onboarding sequence. Thanh toán thất bại → tag `payment_failed`, gửi email "Có vẻ thanh toán gặp lỗi — click đây để thử lại".

---

#### 2.5 Stage 5: ONBOARDING (Kích Hoạt)

**Mục tiêu**: Khách hàng mới đạt được "giá trị đầu tiên" (First Value — Aha Moment) càng sớm càng tốt.

Đây là stage QUYẾT ĐỊNH retention: khách hàng có ở lại không phụ thuộc vào việc họ có thấy giá trị trong 7 ngày đầu không.

| Yếu tố | Nội dung |
|--------|----------|
| **Mục tiêu** | 90% khách hàng hoàn thành onboarding trong 7 ngày; ≤ 5% refund rate |
| **Content chính** | Video hướng dẫn cài đặt từng bước (step-by-step tutorial); Welcome email sequence 7 ngày: Day 1 "Chào mừng + cài đặt", Day 3 "Chạy EA đầu tiên", Day 5 "Đọc backtest report", Day 7 "Tinh chỉnh tham số"; Nhóm Zalo/VIP group invite; FAQ + Troubleshooting guide |
| **Metric** | Onboarding Completion Rate, Time to First Value (TTFV), Product Activation Rate, Refund Rate, Support Ticket Volume |
| **Channel chính** | Email (onboarding drip), Zalo Group VIP, Video hướng dẫn (YouTube unlisted), Knowledge Base/Help Center |
| **Tool** | Email Marketing, Zalo Group, Help Desk |
| **Lead Magnet** | (Không cần — đã là khách hàng) Bonus: "Khóa học nâng cao miễn phí sau khi hoàn thành onboarding" |
| **Content Pillar** | Support + Quick Win: giúp khách thành công càng nhanh càng tốt |

**Automation Trigger**: Sau 3 ngày không có hoạt động → CRM gửi email "Bạn cần giúp gì không?" + tạo task cho CS team gọi check-in. Sau 7 ngày chưa hoàn thành onboarding → escalate lên supervisor, gọi điện trực tiếp. Khách hoàn thành onboarding → CRM chuyển sang stage "Active Customer".

---

#### 2.6 Stage 6: RETENTION & REFERRAL (Trung Thành & Giới Thiệu)

**Mục tiêu**: Khách hàng ở lại lâu dài, mua thêm sản phẩm (upsell/cross-sell), và giới thiệu người mới.

| Yếu tố | Nội dung |
|--------|----------|
| **Mục tiêu** | Retention rate ≥ 80% sau 12 tháng; Referral rate ≥ 15% khách hàng giới thiệu ít nhất 1 người; Upsell rate ≥ 20% |
| **Content chính** | Newsletter hàng tuần: cập nhật tính năng mới, chiến lược mới; Video advanced: chiến lược nâng cao, optimize EA; Cộng đồng VIP: offline meetup, online mastermind; Chương trình affiliate/referral: "Giới thiệu bạn — nhận 10% commission"; Customer spotlight: phỏng vấn khách hàng thành công, khoe thành tích |
| **Metric** | Churn Rate, Customer Lifetime Value (LTV), Net Promoter Score (NPS), Referral Count, Upsell Revenue, Repeat Purchase Rate |
| **Channel chính** | Email (VIP newsletter), Zalo Group VIP, Cộng đồng offline, Affiliate Platform |
| **Tool** | CRM (EspoCRM), Email Marketing, Affiliate Software, Survey Tool (NPS) |
| **Lead Magnet** | (Không cần) Incentive: "Early access" tính năng mới; "VIP pass" sự kiện offline; Affiliate commission |
| **Content Pillar** | Community + Growth: xây dựng cộng đồng trung thành, khuyến khích giới thiệu |

**Automation Trigger**: Khách không hoạt động 30 ngày → CRM gửi re-engagement email "Chúng tôi nhớ bạn — đây là những gì bạn đã bỏ lỡ". NPS score < 7 → trigger CS team gọi check-in trong 24h. Khách giới thiệu thành công → CRM gửi email cảm ơn + cập nhật commission.

---

### 3. Conversion Targets (Mục Tiêu Chuyển Đổi)

Dựa trên industry benchmarks cho thị trường trading Việt Nam và funnel B2C có sản phẩm giá 3-50 triệu VNĐ:

| Chặng Chuyển Đổi | Target Rate | Công Thức | Ghi Chú |
|-------------------|-------------|-----------|---------|
| **Awareness → Interest** | 5% | Từ 100,000 reach → 5,000 quan tâm | Đo bằng engagement (like, comment, share, click link) |
| **Interest → Consideration** | 20% | Từ 5,000 quan tâm → 1,000 cân nhắc | Đo bằng webinar registration, demo request |
| **Consideration → Conversion** | 10% | Từ 1,000 cân nhắc → 100 khách hàng | Đo bằng sales call booked → won |
| **Tổng Awareness → Customer** | 1% | 5% × 20% × 10% = 0.1% (baseline); phấn đấu 1% với tối ưu liên tục | Target tham vọng hơn baseline vì sản phẩm có trial + demo |

**Ví dụ thực tế**:
- Với 10,000,000 VNĐ ngân sách quảng cáo, CPM trung bình 50,000 VNĐ → 200,000 reach.
- 200,000 reach × 1% = **2,000 khách hàng tiềm năng** (nếu funnel được tối ưu).
- Với AOV 5 triệu → tổng doanh thu 10 tỷ VNĐ.

---

### 4. Content Mapping Theo Stage

Mỗi stage trong funnel yêu cầu LOẠI NỘI DUNG KHÁC NHAU — không thể dùng video TikTok cho stage Consideration.

| Stage | Loại Content | Kênh Phân Phối | Tần Suất | Người Phụ Trách |
|-------|-------------|----------------|----------|-----------------|
| **Awareness** | Short video (15-60s), Post viral, Infographic, Quiz | TikTok, Facebook, YouTube Shorts, Instagram | 5-7 bài/tuần | ThaoTran |
| **Interest** | Video dài (5-15 phút), Blog, Livestream, Newsletter | YouTube, Website, Facebook Group, Email | 2-3 bài/tuần | ThaoTran |
| **Consideration** | Webinar, Case study, Demo video, Bảng so sánh, FAQ | Email, Zalo 1-1, Landing Page | 1-2 webinar/tháng | ThaoTran + NguyenPhuoc |
| **Conversion** | Sales page, Kịch bản sales, Testimonial video, Chatbot | Landing Page, Zalo, Điện thoại | Liên tục (automation) | NguyenPhuoc |
| **Onboarding** | Tutorial video, Welcome email, FAQ, Knowledge base | Email, Zalo Group, YouTube (unlisted) | Sequence tự động 7 ngày | ThaoTran |
| **Retention** | Newsletter, Video nâng cao, Event offline, Spotlight | Email VIP, Zalo Group VIP, Offline | 1-2 lần/tháng | ThaoTran |

---

### 5. Lead Magnet Cho Từng Stage

Lead magnet là "nam châm" hút lead vào đúng stage — mỗi stage cần magnet khác nhau dựa trên mức độ nhận thức.

| Stage | Mức Độ Nhận Thức | Lead Magnet | Hình Thức | Mục Đích |
|-------|------------------|-------------|-----------|----------|
| **Awareness** | Unaware / Problem-Aware | "Checklist 5 bước tự động hóa giao dịch" (PDF); "7 sai lầm chết người khi trade tay" (eBook); Quiz "Bạn thuộc loại trader nào?" | Tải về (cần email/SĐT) | Thu thập contact đầu tiên |
| **Interest** | Solution-Aware | Webinar "Demo EA hoạt động thực tế"; Mini-course 3 ngày "Nhập môn EA Trading"; Case study video ngắn gọn | Đăng ký (cần email) | Xây dựng lòng tin, demo sản phẩm |
| **Consideration** | Product-Aware | Demo bot miễn phí 7 ngày; Trial EA chạy tài khoản demo; Phiên tư vấn 1-1 30 phút; Personalized trading plan | Đăng ký (cần xác nhận) | Cho trải nghiệm thực tế, phá vỡ objection |
| **Conversion** | Most-Aware | Bonus khi mua hôm nay (coaching 1-1, thư viện EA, VPS free) | Tự động add vào đơn hàng | Tăng perceived value, tạo urgency |

**Quy tắc Lead Magnet**:
- **Phải giải quyết 1 vấn đề cụ thể** — không chung chung.
- **Phải dùng được ngay** — ít nhất 1 quick win trong 5 phút đầu.
- **Phải dẫn đến bước tiếp theo tự nhiên** — magnet không phải "điểm chết".

---

## PHẦN II: PIPELINE CRM — ESPOCRM STAGES

### 6. Pipeline CRM Stages (EspoCRM)

Pipeline CRM do **NguyenPhuoc** phụ trách triển khai trên EspoCRM, ánh xạ 1-1 với funnel marketing:

| # | Stage CRM | Mô Tả | Ánh Xạ Funnel | Trigger Automation |
|---|-----------|-------|---------------|-------------------|
| **1** | **Lead Mới** | Lead vừa vào hệ thống từ bất kỳ nguồn nào (ads, organic, referral). Chưa có tương tác sâu. | Awareness → Interest | Gửi email welcome ngay lập tức; tag nguồn (utm_source); gán lead score = 0 |
| **2** | **Đã Liên Hệ** | Đã có tương tác đầu tiên: mở email, click link, reply, hoặc chat Zalo. Lead thể hiện sự quan tâm. | Interest | Nếu mở email > 3 lần → tăng lead score +10; nếu click link → tăng +20 và alert sales |
| **3** | **Đang Tư Vấn** | Đang trong quá trình trao đổi: tham gia webinar, chat Zalo với sales, hoặc gọi điện tư vấn. | Consideration | Tạo task "Gọi lại sau 48h nếu chưa chốt"; tag `webinar_attended` nếu tham gia webinar; nếu không phản hồi sau 5 ngày → re-engagement email |
| **4** | **Gửi Proposal** | Đã gửi báo giá, link thanh toán, hoặc proposal chi tiết. Đang chờ quyết định. | Consideration → Conversion | Gửi email "Proposal của bạn sắp hết hạn" sau 3 ngày; tạo task "Follow-up proposal" sau 24h; nếu không phản hồi sau 7 ngày → chuyển về "Đang Tư Vấn" |
| **5** | **Chốt (Won)** | Đã thanh toán thành công. Trở thành khách hàng chính thức. | Conversion | Chuyển sang stage "Onboarding"; gửi email xác nhận + welcome sequence; assign CS team; gửi invoice |
| **5b** | **Chốt (Lost)** | Lead từ chối mua hoặc hết hạn không phản hồi sau 3 lần follow-up. | — | Gửi email "Cảm ơn đã quan tâm" + "Để lại phản hồi giúp chúng tôi"; chuyển vào nurture sequence 30 ngày; tag lý do thua (giá, chưa cần, chọn đối thủ) |
| **6** | **Onboarding** | Khách hàng mới, đang trong quá trình kích hoạt sản phẩm (7 ngày đầu). | Onboarding | Kích hoạt onboarding email sequence 7 ngày; tạo task CS check-in ngày 3 và 7; theo dõi tiến độ hoàn thành |
| **7** | **Active Customer** | Khách đã hoàn thành onboarding, đang sử dụng sản phẩm tích cực. Sẵn sàng cho upsell/cross-sell. | Retention/Referral | Gửi newsletter hàng tuần; tag `ready_for_upsell` nếu dùng sản phẩm > 30 ngày; mời tham gia affiliate program; gửi NPS survey mỗi quý |

---

### 7. Trường Dữ Liệu CRM Bắt Buộc

Mỗi lead/contact trong EspoCRM phải có tối thiểu các trường sau để đảm bảo tracking và automation hoạt động:

| Trường | Kiểu | Mô Tả | Bắt Buộc |
|--------|------|-------|----------|
| `lead_source` | Enum | Nguồn lead: Facebook Ads, TikTok, Organic, Referral, Webinar, Zalo | ✅ |
| `lead_score` | Integer | Điểm lead (0-100) dựa trên hành vi | ✅ |
| `pipeline_stage` | Enum | Stage hiện tại trong CRM | ✅ |
| `funnel_stage` | Enum | Stage hiện tại trong funnel marketing | ✅ |
| `product_interest` | Multi-enum | Sản phẩm quan tâm: MQL5_Course, OPC_Challenge, Custom_Bot | ✅ |
| `persona_type` | Enum | Phân loại persona: TraderTay, LapTrinhVien, Newbie, Investor, B2B | Khuyến nghị |
| `last_contact_date` | Date | Ngày liên hệ cuối cùng | ✅ |
| `next_action` | Text | Hành động tiếp theo cần làm | ✅ |
| `lost_reason` | Enum | Lý do thua: Giá_cao, Chưa_cần, Chọn_đối_thủ, Không_liên_lạc_được | Khi Lost |

---

### 8. Automation Triggers — Kịch Bản Tự Động

#### 8.1 Trigger Khi Lead Vào Stage Mới

| Khi Lead Vào Stage | Hành Động Tự Động | Timing |
|-------------------|-------------------|--------|
| **Lead Mới** | Gửi email welcome + lead magnet (checklist/eBook); Tag nguồn UTM; Lead score = 0 | Ngay lập tức |
| **Đã Liên Hệ** | Tăng lead score +10; Gửi nội dung stage Interest (webinar invite) | Trong 1 giờ |
| **Đang Tư Vấn** | Assign cho sales rep; Tạo task "Gọi trong 24h"; Gửi calendar link đặt lịch | Ngay lập tức |
| **Gửi Proposal** | Gửi email proposal; Tạo task follow-up 24h, 72h; Gửi SMS/Zalo nhắc | Ngay lập tức |
| **Chốt (Won)** | Gửi email cảm ơn + invoice; Kích hoạt onboarding sequence; Assign CS team | Ngay lập tức |
| **Chốt (Lost)** | Gửi email feedback; Chuyển vào nurture sequence 30 ngày; Tag lý do | Sau 24h |
| **Onboarding** | Gửi welcome video; Sequence email 7 ngày; Tạo task CS check-in day 3, 7 | Ngay lập tức |
| **Active Customer** | Gửi VIP newsletter; Tag `ready_for_upsell` sau 30 ngày; Mời affiliate | Định kỳ |

#### 8.2 Trigger Dựa Trên Hành Vi

| Hành Vi | Điều Kiện | Hành Động Tự Động |
|---------|-----------|-------------------|
| **Mở email > 3 lần, không click** | 7 ngày | Tăng lead score +10; Gửi email khác với subject line mới |
| **Click link nhưng không mua** | 3 ngày | Retargeting ads; Gửi case study; Tạo task sales gọi |
| **Tham gia webinar > 80% thời lượng** | — | Tag `hot_lead`; Tăng lead score +30; Tạo task sales gọi trong 24h |
| **Không mở email nào trong 30 ngày** | — | Chuyển vào re-engagement sequence; Giảm lead score -20 |
| **Visit landing page giá > 3 lần** | 7 ngày | Gửi ưu đãi giới hạn; Tạo task sales gọi "Bạn cần giúp gì?" |
| **Từ chối qua Zalo/điện thoại** | — | Tag `objection_price` hoặc `objection_trust`; Gửi content giải quyết objection đó |
| **Hoàn thành onboarding** | — | Chuyển sang Active Customer; Gửi NPS survey đầu tiên |
| **Không hoạt động 30 ngày (Active Customer)** | — | Gửi re-engagement email; Tạo task CS gọi check-in |

#### 8.3 Lead Scoring Model

```
Điểm khởi đầu: 0
+5  : Mở email
+10 : Click link trong email
+10 : Xem video > 50%
+15 : Download lead magnet
+20 : Đăng ký webinar
+30 : Tham gia webinar > 80%
+25 : Gửi tin nhắn Zalo/chat
+40 : Yêu cầu demo/trial
+50 : Book lịch tư vấn
+100: Thanh toán (Won)

-10 : Unsubscribe email
-20 : Không hoạt động 30 ngày
-50 : Spam report
```

**Ngưỡng hành động**:
- **0-20** (Cold Lead) → Nuôi dưỡng bằng content tự động
- **21-50** (Warm Lead) → Gửi content sâu hơn, mời webinar
- **51-80** (Hot Lead) → Sales chủ động liên hệ, gửi proposal
- **81-100** (Ready to Buy) → Ưu tiên cao nhất, gọi ngay trong 2h

---

## PHẦN III: KPI & ĐO LƯỜNG

### 9. KPI Theo Stage

| Stage | KPI Chính | Target | Tần Suất Đo | Cách Tính |
|-------|-----------|--------|-------------|-----------|
| **Awareness** | Impressions | 50K-200K/tháng | Hàng tuần | Meta Ads Manager, TikTok Analytics |
| | Reach | 30K-100K/tháng | Hàng tuần | Số người duy nhất thấy nội dung |
| | CPM | < 50,000 VNĐ | Hàng tuần | Tổng chi phí / Impressions × 1000 |
| **Interest** | New Leads | 500-2,000/tháng | Hàng ngày | Số lead mới vào CRM |
| | Cost per Lead (CPL) | < 50,000 VNĐ | Hàng tuần | Tổng chi phí / Số lead mới |
| | Email Open Rate | > 25% | Hàng tuần | Số mở / Số gửi |
| **Consideration** | Webinar Registrations | 100-500/tháng | Mỗi webinar | Đăng ký webinar |
| | Webinar Attendance | > 40% register | Mỗi webinar | Tham gia / Đăng ký |
| | Demo Requests | 30-100/tháng | Hàng tuần | Số yêu cầu demo/trial |
| **Conversion** | Sales Conversion Rate | > 30% (sales call) | Hàng tháng | Won / Tổng số cơ hội |
| | Revenue | Theo target doanh thu | Hàng tháng | Tổng giá trị đơn hàng |
| | CPA (Cost per Acquisition) | < 500,000 VNĐ | Hàng tháng | Tổng chi phí / Số khách mới |
| | Average Order Value (AOV) | 3-10 triệu VNĐ | Hàng tháng | Tổng doanh thu / Số đơn |
| **Onboarding** | Time to First Value | < 3 ngày | Liên tục | Ngày đạt First Value - Ngày mua |
| | Onboarding Completion | > 90% | Liên tục | Hoàn thành / Tổng khách mới |
| | Refund Rate | < 5% | Hàng tháng | Số refund / Tổng đơn |
| **Retention** | Monthly Churn Rate | < 5% | Hàng tháng | Số rời / Tổng khách đầu kỳ |
| | Customer LTV | > 15 triệu VNĐ | Hàng quý | AOV × Số lần mua trung bình |
| | NPS | > 50 | Hàng quý | % Promoters - % Detractors |
| | Referral Rate | > 15% | Hàng quý | Khách giới thiệu / Tổng khách |

---

### 10. Dashboard Tổng Quan (Daily/Weekly/Monthly)

**Daily Metrics** (theo dõi hàng ngày):
- New Leads hôm nay
- Leads theo stage
- Sales call hôm nay
- Doanh thu hôm nay

**Weekly Metrics** (họp team hàng tuần):
- Tổng leads mới / tuần
- CPL trung bình
- Số webinar registration + attendance
- Tỷ lệ chốt sales call
- Pipeline value (tổng giá trị cơ hội đang mở)

**Monthly Metrics** (báo cáo tháng):
- Tổng doanh thu
- CPA
- Conversion rate toàn funnel
- Churn rate
- LTV
- ROI marketing (Doanh thu / Chi phí marketing)

---

## PHẦN IV: QUY TRÌNH & TÍCH HỢP

### 11. Checklist Thiết Kế Funnel — 10 Điểm Kiểm Tra

Trước khi phê duyệt bất kỳ funnel design nào, xác nhận từng mục:

- [ ] **Đủ 6 stage?** Awareness → Interest → Consideration → Conversion → Onboarding → Retention/Referral — không thiếu stage nào.
- [ ] **Có content cho mỗi stage?** Mỗi stage có ít nhất 3 loại content khác nhau, được phân công người sản xuất rõ ràng.
- [ ] **Có lead magnet mỗi stage?** TOFU (checklist, eBook, quiz), MOFU (webinar, mini-course), BOFU (demo, trial, tư vấn).
- [ ] **Có automation kết nối các stage?** Lead từ stage này sang stage khác không bị "rơi" — mọi trigger đều được định nghĩa.
- [ ] **CRM pipeline ánh xạ đúng funnel?** 7 stage CRM khớp với 6 stage funnel (Conversion map sang 2 stage: Won/Lost).
- [ ] **Có metric cho từng stage?** Mỗi stage có ít nhất 3 KPI, target rõ ràng, tần suất đo được xác định.
- [ ] **Conversion targets có thực tế không?** So sánh với industry benchmarks, điều chỉnh nếu quá tham vọng hoặc quá thấp.
- [ ] **Lead scoring model đã được định nghĩa?** Có barem điểm rõ ràng cho từng hành vi, ngưỡng hành động cho sales.
- [ ] **Có quy trình cho Lost leads?** Lost không phải "chết" — có nurture sequence, tag lý do, cơ hội quay lại.
- [ ] **Đã tích hợp tool?** EspoCRM, Email Marketing, Webinar Platform, Payment Gateway — tất cả kết nối và tự động hóa.

Nếu thiếu bất kỳ mục nào → quay lại thiết kế stage tương ứng, không bàn giao khi chưa hoàn chỉnh.

---

### 12. Tích Hợp Đa Agent — Phân Công & Phối Hợp

Funnel & Pipeline Design là kết quả của sự phối hợp giữa 3 agent chính:

```
┌─────────────────────────────────────────────────────────┐
│              FUNNEL & PIPELINE DESIGN                    │
│                                                          │
│  AlexHormozi                  NguyenPhuoc                │
│  (Thiết kế funnel strategy)   (Triển khai CRM pipeline)  │
│       │                              │                   │
│       │    Funnel 6 stage            │ Pipeline 7 stage  │
│       │    + Conversion targets      │ + EspoCRM setup   │
│       │    + Lead magnet strategy    │ + Automation rules │
│       │    + Metric definitions      │ + Lead scoring     │
│       │                              │                   │
│       └──────────┬───────────────────┘                   │
│                  │                                       │
│                  ▼                                       │
│            ThaoTran                                      │
│       (Sản xuất content mỗi stage)                       │
│       + Content calendar                                 │
│       + Video, bài viết, webinar                         │
│       + Lead magnet sản xuất                             │
└─────────────────────────────────────────────────────────┘
```

#### Vai Trò Cụ Thể

| Agent | Trách Nhiệm | Output Chính | Khi Nào Được Gọi |
|-------|-------------|-------------|------------------|
| **AlexHormozi** | Thiết kế kiến trúc funnel 6 stage; Xác định conversion targets; Thiết kế lead magnet strategy; Phân tích KPI và ROI funnel | `funnel_design`, `conversion_targets` | Khi cần thiết kế funnel mới hoặc tối ưu funnel hiện tại |
| **NguyenPhuoc** | Triển khai pipeline CRM (EspoCRM); Cấu hình 7 stage CRM; Thiết lập automation triggers; Xây dựng lead scoring model; Tích hợp tool (email, webinar, payment) | `pipeline_stages`, `automation_rules` | Khi cần triển khai CRM pipeline hoặc tự động hóa quy trình |
| **ThaoTran** | Sản xuất content cho từng stage; Lên content calendar; Sản xuất lead magnet (PDF, video, webinar); Viết email sequence, kịch bản video | Content assets, email sequences | Khi cần sản xuất nội dung cho từng stage của funnel |

#### Quy Trình Phối Hợp Chuẩn

1. **AlexHormozi** thiết kế funnel strategy → output: `funnel_design` (6 stage + conversion targets + lead magnet plan).
2. **NguyenPhuoc** nhận `funnel_design`, triển khai pipeline CRM → output: `pipeline_stages`, `automation_rules`, `lead_scoring_model`.
3. **ThaoTran** nhận cả `funnel_design` và `pipeline_stages`, sản xuất content → output: content assets cho từng stage.
4. **NguyenPhuoc** tích hợp content assets vào CRM automation → funnel hoàn chỉnh, sẵn sàng vận hành.

---

### 13. Quy Trình Thiết Kế Funnel Mới (Từ Đầu)

Khi được giao nhiệm vụ thiết kế funnel cho sản phẩm/campaign mới:

#### Bước 1: Thu Thập Input
- Nhận `icp` (chân dung khách hàng) từ skill `icp-persona-design`
- Nhận `offer_design` (thiết kế offer + giá) từ skill `offer-design`
- Nhận `content_strategy` (chiến lược nội dung) từ skill `content-strategy`
- Nhận `channels` (kênh phân phối) từ market research

#### Bước 2: Thiết Kế Funnel (AlexHormozi)
- Xác định 6 stage funnel cho offer cụ thể
- Thiết lập conversion targets (dựa trên industry benchmarks + điều chỉnh)
- Thiết kế lead magnet cho từng stage
- Xác định KPI cho từng stage
- **Output**: `funnel_design`

#### Bước 3: Triển Khai CRM Pipeline (NguyenPhuoc)
- Tạo 7 stage pipeline trong EspoCRM
- Cấu hình trường dữ liệu bắt buộc
- Thiết lập automation triggers
- Xây dựng lead scoring model
- Tích hợp tool: email, webinar, payment, Zalo
- **Output**: `pipeline_stages`

#### Bước 4: Sản Xuất Content (ThaoTran)
- Lên content calendar cho từng stage
- Sản xuất content: video, bài viết, webinar script
- Sản xuất lead magnet: PDF, mini-course, demo setup
- Viết email sequences: welcome, nurture, re-engagement
- **Output**: Content assets

#### Bước 5: Tích Hợp & Test
- Tích hợp content vào CRM automation
- Chạy test end-to-end: từ lead source → CRM → automation → sale
- Kiểm tra từng trigger hoạt động đúng
- Đo baseline metrics tuần đầu tiên

#### Bước 6: Launch & Tối Ưu
- Launch funnel
- Theo dõi KPI hàng ngày
- Tối ưu stage có conversion rate thấp nhất trước (bottleneck)
- Cập nhật `funnel_design` và `pipeline_stages` dựa trên dữ liệu thực tế

---

### 14. Dấu Hiệu Funnel Gặp Vấn Đề — Và Cách Khắc Phục

| Triệu Chứng | Stage Bị Ảnh Hưởng | Nguyên Nhân Có Thể | Cách Khắc Phục |
|-------------|-------------------|-------------------|----------------|
| Reach cao nhưng ít lead | Awareness → Interest | Content không đủ hấp dẫn để click; CTA yếu; Lead magnet không đủ giá trị | Cải thiện hook trong 3 giây đầu; Đổi lead magnet mạnh hơn; A/B test CTA |
| Nhiều lead nhưng ít webinar registration | Interest → Consideration | Email content không thuyết phục; Webinar topic không trúng pain point; Timing không phù hợp | Cá nhân hóa email invite; Đổi webinar topic; Test nhiều khung giờ |
| Webinar đông nhưng ít sales | Consideration → Conversion | Webinar không đủ thuyết phục; Thiếu urgency; Sales team chưa follow-up kịp | Cải thiện webinar script; Thêm ưu đãi giới hạn; Tự động hóa follow-up trong 24h |
| Nhiều đơn nhưng refund cao | Onboarding | Onboarding quá phức tạp; Khách không thấy giá trị nhanh; Support chậm | Đơn giản hóa onboarding; Thêm quick win ngày 1; Tăng tốc độ phản hồi support |
| Khách rời sau 3-6 tháng | Retention | Thiếu content mới; Không có upsell path; Cộng đồng không active | Tăng tần suất content VIP; Tạo upsell ladder; Tổ chức event cộng đồng |

---

## PHẦN V: NGUYÊN TẮC & LƯU Ý

### 15. Nguyên Tắc Của AlexHormozi Trong Thiết Kế Funnel

1. **The Market Is a Mirror**: Funnel phản ánh chính xác hành vi thực tế của khách hàng, không phải những gì bạn MONG họ làm. Nếu conversion rate thấp → funnel sai, không phải khách hàng sai.
2. **One Stage, One Goal**: Mỗi stage chỉ phục vụ MỘT mục tiêu duy nhất. Stage nào cũng muốn bán hàng = không stage nào bán được hàng.
3. **Value First, Ask Second**: Luôn cung cấp giá trị TRƯỚC khi yêu cầu hành động. Stage Awareness cho đi miễn phí; đừng đòi mua ở lần chạm đầu tiên.
4. **Remove Friction, Not Add Steps**: Mỗi bước thêm vào funnel phải được biện minh bằng dữ liệu. Nếu bỏ 1 bước mà conversion không giảm → bỏ luôn.
5. **Test Everything**: Không có funnel nào hoàn hảo từ lần đầu. A/B test subject line, CTA, lead magnet, webinar script — liên tục.

### 16. Nguyên Tắc Của NguyenPhuoc Trong Triển Khai CRM

1. **Automation First, Manual Second**: Mọi quy trình lặp lại phải được tự động hóa. Sales chỉ can thiệp khi lead đạt ngưỡng Hot (score > 50).
2. **Data Integrity**: Mọi trường CRM bắt buộc phải được điền đầy đủ. Không có lead "ma" không rõ nguồn gốc.
3. **Speed Wins**: Lead Hot phải được liên hệ trong vòng 2 giờ. Mỗi giờ trễ → conversion rate giảm 10%.
4. **Lost ≠ Dead**: Lost leads phải được nuôi dưỡng ít nhất 30 ngày trước khi chuyển vào archive. 20% doanh thu đến từ follow-up lost leads.
5. **EspoCRM là Single Source of Truth**: Mọi dữ liệu funnel phải được ghi nhận trong CRM. Không có Excel song song, không có "tôi nhớ là...".

---

## Ghi Chú Phiên Bản

- **1.0.0-dev**: Phiên bản khởi tạo — merge funnel architecture (AlexHormozi) + pipeline CRM design (NguyenPhuoc). Bao gồm: 6 stage funnel, 7 stage CRM pipeline, conversion targets, content mapping, lead magnet strategy, automation triggers, KPI framework, checklist 10 điểm, tích hợp đa agent.

---

*Version: 1.0.0-dev | Agents: AlexHormozi, NguyenPhuoc | Category: Strategy*
*© Hùng AAI — Auto & AI Trading*
