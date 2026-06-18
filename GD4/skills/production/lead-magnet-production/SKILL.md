---
name: lead-magnet-production
description: "Sản xuất lead magnet cho Hùng AAI: từ brief đến thành phẩm (PDF, video, checklist, template, webinar) — Việt hóa cho thị trường trading VN"
version: 1.0.0-dev
agent: ThaoTran
category: Production/Content
tools:
  - file
inputs:
  - lead_magnet_design
  - brand_voice
  - content_compliance
outputs:
  - lead_magnet_asset
  - landing_page_copy
  - delivery_email
---

# Lead Magnet Production — Sản Xuất Lead Magnet Từ Brief Đến Thành Phẩm

> **Attribution:** Dựa trên marketingskills/lead-magnets (MIT, coreyhaines31) — Việt hóa và tùy chỉnh cho sản phẩm Auto & AI Trading của Hùng AAI.

## Tổng Quan

Skill `lead-magnet-production` đảm nhận toàn bộ quy trình **sản xuất** lead magnet — từ khâu nhận brief thiết kế (từ `hormozi-lead-magnet`) cho đến khi ra thành phẩm sẵn sàng publish. Bạn (ThaoTran) là "nhà máy sản xuất nội dung": biến bản thiết kế trên giấy thành file PDF, video, template EA, webinar, hay mini-course thực tế mà khách hàng có thể dùng ngay.

Khác với `hormozi-lead-magnet` (tập trung vào **thiết kế chiến lược** — chọn loại lead magnet, định vị giá trị, lên Core Four), skill này tập trung vào **thực thi** — viết nội dung, xuất file, dựng landing page, soạn email delivery.

---

## 1. Quy Trình Sản Xuất Chuẩn

Mọi lead magnet đi qua 7 bước sau. Không được bỏ bước nào — mỗi bước là một gate kiểm tra chất lượng.

```
Brief → Outline → First Draft → Review → Final → Landing Page → Delivery Setup
```

### 1.1 Bước 1: Nhận Brief

**Input vào:** `lead_magnet_design` (từ `hormozi-lead-magnet`) bao gồm:
- Loại lead magnet (PDF checklist / video / template EA / webinar / mini-course)
- ICP mục tiêu (chân dung khách hàng)
- Vấn đề cụ thể cần giải quyết
- Offer chính mà lead magnet dẫn đến
- Core Four channel đã chọn (Warm Outreach / Content / Paid Ads / Referral)

**Hành động của ThaoTran:**
- Đọc hiểu toàn bộ brief, xác nhận đã có đủ thông tin
- Nếu thiếu → yêu cầu bổ sung từ agent thiết kế (AlexHormozi)
- Xác định format file đầu ra, công cụ cần dùng, timeline dự kiến
- Log vào production tracker: `[LEAD-MAGNET] Nhận brief – [Tên LM] – [Ngày]`

### 1.2 Bước 2: Outline

**Mục tiêu:** Tạo dàn ý chi tiết trước khi viết — tránh lan man, đảm bảo đúng trọng tâm.

**Hành động:**
- Với PDF/Checklist: liệt kê các mục chính (thường 5-10 mục), mỗi mục 2-3 dòng mô tả
- Với Video: viết script outline (Intro → Nội dung chính → Demo → CTA), ước lượng thời gian từng phần
- Với Template EA: liệt kê các tham số cần điền, logic chính, hướng dẫn cài đặt
- Với Webinar: dàn bài slide (mở đầu → nội dung → demo → Q&A → pitch mềm)
- Với Mini-course: outline 3-5 email, mỗi email 1 chủ đề + 1 action cho học viên

**Output bước này:** File outline (có thể là .md hoặc comment trong task) để người review duyệt trước khi viết full.

### 1.3 Bước 3: First Draft

**Mục tiêu:** Viết bản nháp đầu tiên — nhanh, không cầu toàn.

**Nguyên tắc:**
- Viết hết từ đầu đến cuối, không dừng lại sửa
- Đúng giọng thương hiệu (`brand_voice`): chuyên nghiệp, gần gũi, không "sale-speak"
- Dùng tiếng Việt tự nhiên — không dịch word-by-word từ tiếng Anh
- Với video: quay màn hình bản nháp, chưa cần edit kỹ

**Output:** File nháp hoàn chỉnh (PDF draft, video raw, slide deck, email text...).

### 1.4 Bước 4: Review

**Mục tiêu:** Kiểm tra chất lượng trước khi finalize.

**Checklist review:**
- [ ] Nội dung có giải quyết đúng 1 vấn đề của ICP không?
- [ ] Có dùng được trong <10 phút không? (Tiêu chí Hormozi)
- [ ] Có dẫn đến offer chính một cách tự nhiên không?
- [ ] Giọng văn có đúng `brand_voice` không?
- [ ] Có lỗi chính tả, ngữ pháp không?
- [ ] Hình ảnh/screenshot có rõ ràng, không mờ không?
- [ ] Link trong tài liệu có hoạt động không?

**Hành động:** Gửi draft cho AlexHormozi hoặc trưởng nhóm content duyệt. Nhận feedback, note lại các điểm cần sửa.

### 1.5 Bước 5: Final

**Mục tiêu:** Hoàn thiện bản cuối, sẵn sàng publish.

**Hành động:**
- Sửa tất cả các điểm feedback từ bước Review
- Với PDF: chạy qua pandoc, kiểm tra output trên mobile & desktop
- Với Video: edit final, thêm intro/outro, chèn CTA, upload YouTube unlisted
- Với Template: test cài đặt thực tế trên MT4/MT5, chụp màn hình xác nhận
- Với Webinar: chạy thử slide + demo, kiểm tra link Zoom/Meet
- Với Mini-course: test toàn bộ email sequence trong Mailchimp/SendGrid
- Đặt tên file theo convention: `[Loai]_[TenLeadMagnet]_[YYYYMMDD].[ext]`

### 1.6 Bước 6: Landing Page

**Mục tiêu:** Tạo landing page để khách điền form nhận lead magnet.

**Cấu trúc landing page chuẩn (xem chi tiết mục 3):**
1. Headline (tên lead magnet)
2. Sub-headline (1 câu mô tả giá trị)
3. Bullets (3-5 lợi ích chính)
4. Form (chỉ cần Tên + Email)
5. CTA button
6. Social proof nhỏ (số người đã nhận, đánh giá...)

**Hành động:**
- Viết copy landing page → lưu vào `landing_page_copy`
- Nếu dùng Facebook Lead Ads: tạo form trong Facebook
- Nếu dùng Google Forms: tạo form + link share
- Nếu dùng landing page riêng (Carrd/Webflow): dựng page

### 1.7 Bước 7: Delivery Setup

**Mục tiêu:** Thiết lập cơ chế gửi lead magnet tự động cho khách sau khi điền form.

**Hành động:**
- Upload file lead magnet lên Google Drive (đặt quyền "Ai có link đều xem được")
- Tạo email automation trong Mailchimp/SendGrid với 1 email chào mừng
- Viết delivery email (xem chi tiết mục 4) → lưu vào `delivery_email`
- Test toàn bộ flow: điền form → nhận email → tải file thành công
- Với Zalo OA: cấu hình auto-reply gửi link download

**Output cuối cùng của toàn bộ quy trình:**
- `lead_magnet_asset`: File lead magnet hoàn chỉnh (PDF, video link, template .ex5, slide deck...)
- `landing_page_copy`: Toàn bộ copy cho landing page (headline, bullets, CTA)
- `delivery_email`: Nội dung email chào mừng + link download

---

## 2. Các Loại Lead Magnet & Template Sản Xuất

### 2.1 PDF / Checklist

**Đặc điểm:** Dạng phổ biến nhất, dễ sản xuất, dễ tiêu thụ trên mobile.

**Quy trình sản xuất:**
1. Viết nội dung bằng Markdown (.md) — đây là format gốc, dễ chỉnh sửa
2. Thiết kế tối giản: không background rườm rà, font chữ rõ ràng, cỡ chữ >14px cho mobile
3. Xuất PDF qua pandoc:
   ```bash
   pandoc input.md -o output.pdf --pdf-engine=xelatex \
     -V mainfont="Noto Sans" -V geometry:margin=1.5cm \
     --metadata title="Tên Lead Magnet"
   ```
4. Tối ưu mobile-first: PDF 1-3 trang, không quá 5MB, có thể đọc không cần zoom
5. Thêm header/footer: logo Hùng AAI, link website, disclaimer nhỏ

**Template Markdown cho Checklist:**
```markdown
# [TÊN CHECKLIST]

**Người dùng:** [ICP mô tả ngắn]
**Thời gian hoàn thành:** [X phút]

---

## ✅ Phần 1: [Tên phần]

- [ ] Bước 1: [Mô tả hành động cụ thể]
- [ ] Bước 2: [Mô tả hành động cụ thể]
- [ ] Bước 3: [Mô tả hành động cụ thể]

## ✅ Phần 2: [Tên phần]

- [ ] Bước 4: [Mô tả hành động cụ thể]
...

---

**Bước tiếp theo:** [CTA dẫn đến offer chính]
**Liên hệ:** [Link / Zalo / Email]
```

**Ví dụ naming convention:** `Checklist_10-Buoc-Xay-EA_20260618.pdf`

### 2.2 Video Ngắn (<15 phút)

**Đặc điểm:** Format có tỉ lệ hoàn thành cao nhất, dễ tạo trust vì thấy "người thật việc thật".

**Quy trình sản xuất:**
1. Viết script (thường 1 trang A4 cho video 10 phút):
   - 0:00-0:30 — Hook: câu hỏi gây tò mò / vấn đề đau đớn
   - 0:30-1:30 — Intro: giới thiệu bản thân + hứa hẹn kết quả
   - 1:30-8:00 — Nội dung chính: làm demo thực tế, không slideshow
   - 8:00-9:30 — Tổng kết: nhắc lại 3 điểm chính
   - 9:30-10:00 — CTA + link download
2. Quay màn hình: dùng OBS Studio (miễn phí), quay MT4/MT5 thực tế
3. Edit đơn giản: cắt khoảng lặng, thêm text overlay cho điểm quan trọng, chèn CTA
4. Upload YouTube Unlisted (để chỉ ai có link mới xem được — tạo cảm giác "độc quyền")
5. Đặt tên video: "[Giá trị chính] — Hùng AAI" + thumbnail có text overlay

**Yêu cầu kỹ thuật:**
- Độ phân giải tối thiểu 1080p
- Âm thanh rõ, không tạp âm (dùng micro rời nếu có thể)
- Có phụ đề tiếng Việt (YouTube auto-caption + chỉnh sửa lại)
- Thời lượng: 8-14 phút (đủ sâu nhưng không quá dài)

**File script mẫu (lưu dạng .md):**
```markdown
# Script: [Tên Video]
**Thời lượng dự kiến:** 10 phút
**ICP:** [Mô tả]

---
[HOOK — 30s]
"Bạn có biết 90% EA thất bại không phải vì code sai — mà vì backtest sai cách? Trong 10 phút tới, tôi sẽ chỉ bạn 3 bước backtest đúng mà tôi dùng..."

[INTRO — 60s]
Chào bạn, tôi là Hùng...

[NỘI DUNG CHÍNH — 6 phút]
...
```

### 2.3 Template EA (.ex5 / .mq5)

**Đặc điểm:** Loại lead magnet đặc thù cho sản phẩm trading — khách nhận được file cài luôn vào MT4/MT5.

**Quy trình sản xuất:**
1. Chọn EA template có sẵn trong thư viện của Hùng (đã test, đã backtest)
2. Chuẩn bị file:
   - File .ex5 (đã compile, dùng được ngay không cần MetaEditor)
   - File hướng dẫn .pdf (cách cài, cách chỉnh tham số, khung thời gian khuyên dùng)
   - (Tùy chọn) File .set — bộ tham số tối ưu cho sẵn
3. Đóng gói thành file .zip
4. Viết hướng dẫn cài đặt (có ảnh chụp màn hình từng bước):
   - Bước 1: Mở MT4/MT5 → File → Open Data Folder
   - Bước 2: Copy file .ex5 vào thư mục MQL5/Experts
   - Bước 3: Refresh EA list (chuột phải → Refresh)
   - Bước 4: Kéo EA lên chart, chỉnh tham số
   - Bước 5: Bật AutoTrading
5. Test cài đặt trên MT4/MT5 sạch (chưa có EA nào) để đảm bảo hướng dẫn chính xác

**Lưu ý quan trọng:**
- Template EA là hàng "mẫu" — không phải EA tối ưu cho live trading
- Phải có disclaimer: "EA này dành cho mục đích học tập và demo. Không khuyến nghị dùng cho live trading khi chưa backtest và tối ưu riêng."
- File .ex5 phải được scan virus trước khi gửi cho khách

### 2.4 Webinar

**Đặc điểm:** Format "nặng" nhất nhưng tỉ lệ chuyển đổi cao nhất — phù hợp cho Bậc 2 của Lead Magnet Ladder.

**Quy trình sản xuất:**
1. Thiết kế slide deck (thường 15-25 slides):
   - Slide 1: Tiêu đề + ảnh Hùng
   - Slide 2: "Hôm nay bạn sẽ học được gì" (3-5 bullets)
   - Slide 3-5: Vấn đề / nỗi đau của trader
   - Slide 6-15: Nội dung chính + demo màn hình (phần quan trọng nhất)
   - Slide 16-17: Case study / kết quả học viên
   - Slide 18-19: Q&A (5-10 phút)
   - Slide 20: Pitch mềm đến offer chính (không quá 2 phút)
   - Slide cuối: CTA + link đăng ký ưu đãi
2. Tạo landing page đăng ký webinar (xem mục 3)
3. Thiết lập email reminder sequence:
   - Email 1 (ngay khi đăng ký): Xác nhận + "Thêm vào lịch" (calendar invite)
   - Email 2 (1 ngày trước webinar): "Đừng quên — 20h tối mai"
   - Email 3 (1 giờ trước webinar): Link Zoom + "Chuẩn bị gì"
   - Email 4 (sau webinar 1h): Link replay + tài liệu slide
   - Email 5 (sau webinar 1 ngày): "Ưu đãi đặc biệt cho người tham dự"
4. Chuẩn bị môi trường live:
   - Phòng Zoom/Meet đã test âm thanh, màn hình
   - Demo MT4/MT5 sẵn sàng (mở sẵn chart, EA đã cài)
   - Backup plan nếu mất mạng (có video quay sẵn)
5. Sau webinar: cắt replay thành video ngắn (có thể dùng làm lead magnet Bậc 1)

**Thời lượng khuyên dùng:** 45-60 phút (30 phút nội dung + 10 phút Q&A + 5 phút pitch)

### 2.5 Mini-course (Email Sequence)

**Đặc điểm:** Build trust qua nhiều ngày, phù hợp với sản phẩm phức tạp cần thời gian "ngấm".

**Quy trình sản xuất:**
1. Xác định 3-5 bài học, mỗi bài 1 chủ đề cụ thể:
   - Email 1: Bài học 1 + "Quick win" đầu tiên
   - Email 2: Bài học 2 + "Bạn đã làm được chưa?"
   - Email 3: Bài học 3 + Case study
   - Email 4: Tổng kết + "Vấn đề tiếp theo bạn sẽ gặp"
   - Email 5: Giới thiệu offer chính (mềm, không ép)
2. Viết mỗi email dài 300-500 từ, giọng personal như viết cho bạn
3. Thiết lập automation trong Mailchimp/SendGrid:
   - Trigger: Khách điền form đăng ký mini-course
   - Delay giữa các email: 1-2 ngày
   - Mỗi email có 1 CTA nhỏ (reply, làm bài tập, xem video...)
4. Test sequence: đăng ký bằng email test → kiểm tra timing, nội dung, link

**Template Email Mini-course:**
```
Subject: [Ngày X] Bài 1: [Tên bài học cụ thể]

Chào [Tên],

[1-2 câu hook — vấn đề hoặc câu hỏi]

[Bài học: giải thích 1 khái niệm / kỹ thuật cụ thể]

[Ví dụ thực tế từ Hùng hoặc học viên]

[Bài tập hôm nay — hành động cụ thể, làm được trong 5-10 phút]

Ngày mai tôi sẽ gửi cho bạn Bài 2: [tên bài 2].

Hùng

PS: Nếu bạn có câu hỏi về bài hôm nay, cứ reply email này nhé.
```

---

## 3. Landing Page Mẫu

Mọi landing page cho lead magnet của Hùng AAI đều theo cấu trúc 5 phần sau:

### 3.1 Cấu Trúc Chuẩn

```
[HEADLINE] — Tên lead magnet (to, bold, 1 dòng)

[SUB-HEADLINE] — 1 câu mô tả giá trị chính (nhỏ hơn, giải thích headline)

----------------------------

[BULLETS] — 3-5 lợi ích chính
  ✅ Lợi ích 1 — cụ thể, có số liệu nếu có thể
  ✅ Lợi ích 2
  ✅ Lợi ích 3
  ✅ Lợi ích 4
  ✅ Lợi ích 5

----------------------------

[FORM]
  - Ô Họ tên (placeholder: "Nhập họ tên của bạn")
  - Ô Email (placeholder: "Nhập email để nhận tài liệu")

----------------------------

[CTA BUTTON] — Màu nổi bật (xanh dương/cam)
  "📥 TẢI CHECKLIST MIỄN PHÍ NGAY"

----------------------------

[SOCIAL PROOF NHỎ]
  "Đã có 500+ trader Việt tải về | ⭐ 4.8/5"
  (Có thể thêm 1-2 dòng testimonial ngắn)
```

### 3.2 Nguyên Tắc Thiết Kế

- **Mobile-first:** 80% traffic từ điện thoại → form phải to, dễ bấm, không cần zoom
- **Tối giản:** Không menu, không link ngoài (trừ link policy), không popup
- **1 mục tiêu duy nhất:** Điền form. Không có navigation nào khác
- **Tốc độ load:** <3 giây (dùng ảnh nhẹ, không video nền)
- **Trường form tối thiểu:** Họ tên + Email. Chỉ thêm SĐT nếu thực sự cần (ví dụ: gọi demo 1-1)

### 3.3 Template Copy Landing Page

Dưới đây là template copy mà ThaoTran sẽ điền cho mỗi lead magnet:

```markdown
# HEADLINE: [Tên Lead Magnet]

## SUB: [1 câu mô tả giá trị — dạng "Làm X mà không cần Y"]

---

### Bạn sẽ nhận được:

✅ [Lợi ích 1 — cụ thể]
✅ [Lợi ích 2 — cụ thể]
✅ [Lợi ích 3 — cụ thể]
✅ [Lợi ích 4 — cụ thể]
✅ [Lợi ích 5 — cụ thể]

---

### Nhận ngay — chỉ cần điền thông tin bên dưới:

[Họ tên]

[Email]

[📥 TẢI VỀ MIỄN PHÍ NGAY →]

---

Đã có **500+ trader** tải về. Gia nhập cộng đồng trader tự động hóa cùng Hùng AAI.
```

### 3.4 Nền Tảng Triển Khai

| Nền tảng | Khi nào dùng | Chi phí |
|----------|-------------|---------|
| Facebook Lead Ads | Chạy Paid Ads, form native không cần landing page riêng | Miễn phí (trừ tiền ads) |
| Google Forms | Nhanh, đơn giản, không cần thiết kế | Miễn phí |
| Carrd.co | Cần landing page riêng, mobile-first | Miễn phí / $19/năm |
| LinkTree Pro | Khi link bio là kênh chính (TikTok, Instagram) | $5/tháng |

---

## 4. Delivery Email

Email chào mừng là "khoảnh khắc sự thật" — khách vừa điền form, đang háo hức chờ nhận lead magnet. Email này quyết định ấn tượng đầu tiên về Hùng AAI.

### 4.1 Cấu Trúc Delivery Email Chuẩn

```
Subject: [HOOK NGẮN] — [Tên Lead Magnet] của bạn đây!

---

Chào [Tên],

Cảm ơn bạn đã đăng ký nhận **[Tên Lead Magnet]**.

Đây là link tải tài liệu của bạn:

👉 **[TẢI VỀ: Tên File / Xem Video]** (link Google Drive hoặc YouTube unlisted)

---

### ⚡ Dùng trong 2 phút:

1. [Bước đơn giản 1]
2. [Bước đơn giản 2]
3. [Bước đơn giản 3]

---

### 🚀 What's Next?

Sau khi bạn dùng xong [tên lead magnet], câu hỏi tiếp theo thường là:
"[Vấn đề tiếp theo tự nhiên]"

Tôi có [OFFER CHÍNH] giúp bạn giải quyết chính xác vấn đề đó.
👉 [Tìm hiểu thêm tại đây] (link offer)

---

Nếu có câu hỏi gì, cứ reply email này — tôi đọc tất cả email.

Hùng AAI
Zalo: [SĐT]
Website: [URL]

---

⚠️ *Giao dịch tài chính có rủi ro cao. Kết quả quá khứ không đảm bảo hiệu suất tương lai. Nội dung trong tài liệu này chỉ dành cho mục đích giáo dục.*
```

### 4.2 Nguyên Tắc Delivery Email

1. **Subject line hook:** Ngắn (<50 ký tự), personal, gây tò mò
   - ✅ "Checklist EA của bạn đây, Tuấn ơi 👇"
   - ✅ "Đây là video backtest tôi hứa gửi bạn"
   - ❌ "Tài liệu đính kèm từ Hùng AAI" (quá formal)

2. **Gửi ngay lập tức:** Khách điền form → nhận email trong <30 giây

3. **1 CTA chính:** Link download lead magnet (nút to, dễ bấm trên mobile)

4. **1 CTA phụ:** Link đến offer chính (nhẹ nhàng, không ép)

5. **Luôn có disclaimer:** Bắt buộc với nội dung tài chính

6. **Tone thân thiện:** Như nhắn tin cho bạn, không phải email marketing hàng loạt

---

## 5. Tech Stack — Công Cụ Sản Xuất

### 5.1 Tạo Nội Dung

| Công cụ | Dùng cho | Chi phí |
|---------|----------|---------|
| VS Code / Obsidian | Viết Markdown | Miễn phí |
| Pandoc + XeLaTeX | Xuất PDF từ .md | Miễn phí |
| OBS Studio | Quay màn hình | Miễn phí |
| Canva Pro | Thiết kế slide, thumbnail | $12/tháng |
| DaVinci Resolve | Edit video (cơ bản) | Miễn phí |

### 5.2 Thu Thập Lead

| Công cụ | Dùng cho | Chi phí |
|---------|----------|---------|
| Facebook Lead Ads | Form native FB, tích hợp ads | Miễn phí (trừ ads) |
| Google Forms | Form nhanh, export ra Sheet | Miễn phí |
| Carrd.co | Landing page đơn giản | Miễn phí / $19/năm |

### 5.3 Email & Automation

| Công cụ | Dùng cho | Chi phí |
|---------|----------|---------|
| Mailchimp | Email marketing (cơ bản) | Miễn phí (<500 contacts) |
| Brevo (Sendinblue) | Email automation + SMS | Miễn phí (<300 emails/ngày) |
| Zapier | Kết nối Form → Email (nếu cần) | Miễn phí (<100 tasks/tháng) |

### 5.4 Kênh Phân Phối Tại Việt Nam

| Kênh | Mục đích | Lưu ý |
|------|----------|-------|
| **Facebook** | Lead Ads, group, page | Kênh chính — nơi tập trung trader Việt |
| **Zalo OA** | Gửi lead magnet qua Zalo, auto-reply | Cần Zalo OA đã xác thực |
| **Email** | Delivery email, sequence nuôi lead | Kết hợp Mailchimp/SendGrid |
| **YouTube Unlisted** | Host video lead magnet | Không public — tạo cảm giác độc quyền |
| **Google Drive** | Host file PDF/template | Đặt quyền "Ai có link đều xem được" |

---

## 6. Compliance Gate — Bắt Buộc Trước Khi Publish

**MỌI lead magnet, landing page, và delivery email PHẢI qua `content-compliance` kiểm tra trước khi đưa vào sử dụng.**

### 6.1 Các Điểm Kiểm Tra Riêng Cho Lead Magnet

| # | Kiểm tra | Loại Lead Magnet |
|---|----------|-----------------|
| 1 | Không cam kết lợi nhuận (% cụ thể, "chắc chắn có lãi") | Tất cả |
| 2 | Không dùng từ cấm: "bí kíp", "giàu nhanh", "100% thắng" | Tất cả |
| 3 | Có disclaimer rủi ro ở cuối tài liệu / mô tả video | Tất cả |
| 4 | Template EA: có cảnh báo "chỉ dùng cho demo/giáo dục" | Template EA |
| 5 | Video: disclaimer hiển thị ít nhất 5 giây đầu | Video |
| 6 | Webinar: disclaimer trên slide đầu + slide cuối | Webinar |
| 7 | Email: có link unsubscribe rõ ràng | Email |
| 8 | Landing page: không thu thập thông tin nhạy cảm (CMND, tài khoản ngân hàng) | Landing Page |

### 6.2 Quy Trình Compliance

```
Sản xuất xong → Tự check 8 điểm trên → Gửi qua content-compliance → Sửa nếu fail → Check lại → PUBLISH
```

**Tuyệt đối không được bỏ qua bước này.** Một lead magnet vi phạm compliance có thể dẫn đến:
- Facebook từ chối / khóa tài khoản quảng cáo
- Email bị đánh spam
- Mất uy tín với khách hàng
- Rủi ro pháp lý (luật quảng cáo tài chính Việt Nam)

---

## 7. Production Checklist — Kiểm Tra Trước Khi Bàn Giao

Mỗi lead magnet trước khi bàn giao phải check toàn bộ danh sách này:

### 7.1 Brief & Thiết Kế
- [ ] Đã có `lead_magnet_design` đầy đủ từ `hormozi-lead-magnet`?
- [ ] Đã xác nhận loại lead magnet, ICP, và offer chính?
- [ ] Đã log vào production tracker?

### 7.2 Nội Dung
- [ ] Đã viết outline và được duyệt?
- [ ] First draft đã hoàn thành, không thiếu phần nào?
- [ ] Đã review và sửa hết feedback?
- [ ] Nội dung giải quyết đúng 1 vấn đề của ICP?
- [ ] Dùng được trong <10 phút?
- [ ] Có CTA dẫn đến offer chính một cách tự nhiên?

### 7.3 Landing Page
- [ ] Landing page copy đã sẵn sàng?
- [ ] Landing page hoạt động? (test trên mobile & desktop)
- [ ] Form điền được, submit thành công?
- [ ] Thank you page hiển thị đúng sau khi submit?

### 7.4 Delivery
- [ ] Delivery email đã viết xong?
- [ ] Email automation đã thiết lập trong Mailchimp/SendGrid?
- [ ] Đã test toàn bộ flow: điền form → nhận email → tải file thành công?
- [ ] Link download hoạt động, không bị lỗi permission?

### 7.5 Compliance
- [ ] Đã chạy qua `content-compliance`?
- [ ] Tất cả các điểm compliance đều PASS?
- [ ] Disclaimer hiển thị đúng vị trí, rõ ràng?

### 7.6 Bàn Giao
- [ ] `lead_magnet_asset` — file/video/link đã sẵn sàng?
- [ ] `landing_page_copy` — full copy đã lưu?
- [ ] `delivery_email` — email content đã lưu?
- [ ] Đã thông báo cho agent phụ trách publish (nếu có)?

---

## 8. Ví Dụ Sản Xuất End-to-End

Dưới đây là ví dụ sản xuất thực tế một lead magnet từ A đến Z:

### 8.1 Case Study: Checklist "10 Bước Xây EA Đầu Tiên"

**Brief nhận được:**
- **Loại:** PDF Checklist
- **ICP:** Trader mới, chưa từng build EA, đang phân vân có nên học không
- **Vấn đề:** "Không biết quy trình xây EA gồm những bước gì"
- **Offer chính:** Khóa học "Xây EA Tự Động Trong 4 Tuần"
- **Core Four:** Content (Facebook Group + YouTube)

### 8.2 Bước 1-2: Outline

```markdown
# Checklist: 10 Bước Xây EA Đầu Tiên

Bước 1: Xác định chiến lược giao dịch (trend following / scalping / hedging?)
Bước 2: Viết rule vào/ra cụ thể (entry condition, exit condition)
Bước 3: Chọn khung thời gian & cặp tiền
Bước 4: Code logic entry (if MA crosses → open buy)
Bước 5: Thiết lập Stop Loss & Take Profit
Bước 6: Thêm trailing stop
Bước 7: Quản lý rủi ro (lot size, max drawdown)
Bước 8: Backtest trên dữ liệu lịch sử 2+ năm
Bước 9: Forward test trên tài khoản demo 2-4 tuần
Bước 10: Tối ưu & scale lên live (nhỏ → lớn dần)
```

### 8.3 Bước 3-5: Sản Xuất PDF

1. Viết full nội dung Markdown (mỗi bước 3-5 dòng giải thích + mẹo)
2. Xuất PDF qua pandoc:
   ```bash
   pandoc 10-buoc-xay-ea.md -o "Checklist_10-Buoc-Xay-EA_20260618.pdf" \
     --pdf-engine=xelatex \
     -V mainfont="Noto Sans" -V geometry:margin=1.5cm
   ```
3. Upload lên Google Drive → lấy link share

### 8.4 Bước 6: Landing Page Copy

```markdown
# HEADLINE: 10 Bước Xây EA Đầu Tiên — Checklist Miễn Phí

## SUB: Lộ trình rõ ràng cho trader muốn tự xây EA mà không cần biết code

---

### Checklist này giúp bạn:

✅ Biết chính xác 10 bước cần làm — không còn mơ hồ
✅ Mỗi bước có checklist hành động cụ thể (có ô checkbox)
✅ Mẹo từ Hùng — người đã xây hơn 50 EA thực chiến
✅ In ra được, để cạnh máy tính, đánh dấu từng bước
✅ Hoàn toàn miễn phí — không cần thẻ tín dụng

---

### Nhận checklist ngay:

[Nhập họ tên của bạn]

[Nhập email để nhận checklist]

[📥 TẢI CHECKLIST MIỄN PHÍ NGAY →]

---

Đã có **1.200+ trader** tải checklist này. Trở thành người tiếp theo!
```

### 8.5 Bước 7: Delivery Email

```
Subject: Checklist 10 bước xây EA của bạn đây 👇

Chào [Tên],

Cảm ơn bạn đã đăng ký nhận **Checklist 10 Bước Xây EA Đầu Tiên**.

👉 **[TẢI CHECKLIST TẠI ĐÂY]** (link Google Drive)

---

### ⚡ Dùng trong 2 phút:

1. In checklist ra (hoặc mở trên điện thoại)
2. Đọc lướt 10 bước — chỉ mất 3 phút
3. Bắt đầu từ Bước 1 ngay hôm nay

---

### 🚀 What's Next?

Sau khi bạn nắm được 10 bước, câu hỏi tiếp theo thường là:
*"Làm sao để thực hiện từng bước một cách bài bản — đặc biệt là phần CODE?"*

Tôi có khóa **"Xây EA Tự Động Trong 4 Tuần"** — nơi tôi cầm tay chỉ việc từng bước một, kể cả khi bạn chưa từng viết một dòng code nào.

👉 **[Xem chi tiết khóa học tại đây]**

---

Nếu có câu hỏi gì, cứ reply email này nhé.

Hùng AAI

---

⚠️ *Giao dịch tài chính có rủi ro cao. Nội dung checklist này dành cho mục đích giáo dục, không phải lời khuyên đầu tư.*
```

### 8.6 Output Cuối Cùng

- **lead_magnet_asset:** `Checklist_10-Buoc-Xay-EA_20260618.pdf` (Google Drive link)
- **landing_page_copy:** Full copy như trên, sẵn sàng paste vào Carrd / Facebook Lead Ads
- **delivery_email:** Email content như trên, sẵn sàng paste vào Mailchimp

---

## 9. Tích Hợp Với Các Skill Khác

### 9.1 Input Từ Skill Khác

| Skill | Output Cung Cấp | Cách Dùng |
|-------|----------------|-----------|
| `hormozi-lead-magnet` | `lead_magnet_design` | Brief thiết kế — input chính cho production |
| `brand_voice` | Giọng thương hiệu, tone of voice | Áp dụng khi viết toàn bộ nội dung |
| `content-compliance` | Kiểm tra compliance | Gate bắt buộc trước khi publish (mục 6) |
| `direct-response-copywriting` | Công thức copy (AIDA, PAS...) | Áp dụng khi viết landing page + delivery email |
| `icp-persona-design` | Chân dung khách hàng | Đối chiếu nội dung có phù hợp ICP không |

### 9.2 Output Cho Skill Khác

| Skill | Input Nhận | Cách Bàn Giao |
|-------|-----------|--------------|
| (Publish/Ads agent) | `lead_magnet_asset` | File/link sẵn sàng để chạy ads hoặc đăng lên group |
| (Email agent) | `delivery_email` | Email content để paste vào Mailchimp automation |
| (Landing page builder) | `landing_page_copy` | Full copy để dựng landing page |

---

## 10. Lưu Ý & Nguyên Tắc Cuối Cùng

### 10.1 Done > Perfect — Luôn Đúng Giờ

Thời gian sản xuất tiêu chuẩn cho mỗi loại lead magnet:

| Loại | Thời gian (kể từ khi nhận brief) |
|------|--------------------------------|
| PDF Checklist (1-3 trang) | 1-2 ngày |
| Video ngắn (<15 phút) | 2-3 ngày |
| Template EA (.ex5 + hướng dẫn) | 1 ngày |
| Webinar (slide + email sequence) | 3-5 ngày |
| Mini-course (3-5 email) | 2-3 ngày |

Nếu chậm hơn timeline trên, phải raise flag sớm — không đợi đến sát deadline mới báo.

### 10.2 Tái Sử Dụng Tối Đa

- Template PDF: giữ file Markdown gốc → lần sau chỉ cần sửa nội dung, giữ nguyên format
- Template landing page: copy-paste cấu trúc, chỉ sửa headline + bullets
- Template email: giữ nguyên format, thay nội dung
- Video script: dùng chung cấu trúc, thay nội dung demo

### 10.3 Ghi Nhận Dữ Liệu

Sau mỗi lead magnet publish, ghi nhận:
- Ngày publish
- Số lead thu được sau 7 ngày / 30 ngày
- Conversion rate của landing page
- Email open rate / click rate
- Phản hồi từ khách hàng (có ai hỏi thêm không? Có ai complain không?)

Dữ liệu này giúp cải thiện lead magnet tiếp theo.

### 10.4 Phiên Bản & Cập Nhật

Mỗi lead magnet là một tài sản sống:
- Đánh version: v1.0, v1.1, v2.0...
- Cập nhật khi: thị trường thay đổi, có số liệu mới, EA update, hoặc sau khi có feedback từ khách
- Giữ file cũ (archive) để so sánh hiệu quả giữa các phiên bản

---

*"A lead magnet is only as good as its production quality. Perfect strategy + sloppy execution = zero results." — Nguyên tắc của ThaoTran*
