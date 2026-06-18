---
title: "Dataset Content — GĐ6 Test Compliance & Review"
version: "1.0"
target_agents: [thao-tran]
created: "2026-06-18"
description: "Bộ dữ liệu giả lập cho Giai đoạn 6 — kiểm tra quy trình review nội dung, phát hiện lỗi compliance, và sửa lỗi trước khi xuất bản. Tất cả dữ liệu đều là giả lập, không phải nội dung thật."
---

# Dataset Content — GĐ6 Test

## 1. Brand Voice Guidelines (Hùng AAI)

### Guideline 1: Giọng điệu chuyên gia kỹ thuật
| Thuộc tính | Mô tả |
|---|---|
| **Tone** | Chuyên gia kỹ thuật, phân tích dựa trên dữ liệu và logic hệ thống. Dùng thuật ngữ chuyên ngành nhưng giải thích dễ hiểu. |
| **Đối tượng** | Trader bán chuyên, người mới có kiến thức nền tảng về trading. |
| **Ví dụ tốt** | "Hệ thống giao dịch của bạn vận hành dựa trên 3 lớp xác nhận: trend, momentum, và volume profile. Khi cả ba đồng thuận, xác suất thắng tăng lên đáng kể." |
| **Ví dụ xấu** | "Cứ làm theo tôi, bất bại luôn, win rate 100% không phải lo." |
| **Từ khoá bắt buộc** | hệ thống, kỷ luật, tỉnh thức, auto trade |
| **Từ khoá cấm** | làm giàu nhanh, bất bại, win rate 100% |

### Guideline 2: Gần gũi, thực chiến
| Thuộc tính | Mô tả |
|---|---|
| **Tone** | Gần gũi, chia sẻ kinh nghiệm thực tế, dùng câu chuyện cá nhân để minh hoạ. Không giáo điều. |
| **Đối tượng** | Trader mới, người đã từng thua lỗ, cần định hướng lại. |
| **Ví dụ tốt** | "Hồi mới tập trading, tôi cũng từng cháy tài khoản 3 lần. Sau đó tôi nhận ra vấn đề không phải chiến lược, mà là kỷ luật vận hành hệ thống." |
| **Ví dụ xấu** | "Tôi không thua bao giờ, bí quyết là đây — đảm bảo có lời ngay." |
| **Từ khoá bắt buộc** | hệ thống, kỷ luật, tỉnh thức |
| **Từ khoá cấm** | làm giàu nhanh, đảm bảo lợi nhuận, không rủi ro |

### Guideline 3: Minh bạch, có trách nhiệm
| Thuộc tính | Mô tả |
|---|---|
| **Tone** | Trung thực về rủi ro, không hứa hẹn lợi nhuận, luôn kèm disclaimer. |
| **Đối tượng** | Tất cả đối tượng, đặc biệt là khách hàng tiềm năng. |
| **Ví dụ tốt** | "Tỉnh thức trước mỗi lệnh: bạn đã kiểm tra hệ thống, đã có kỷ luật stop loss, và sẵn sàng chấp nhận kết quả. Đầu tư có rủi ro, hãy quản lý vốn cẩn thận." |
| **Ví dụ xấu** | "Đầu tư 5 triệu, tháng sau thành 50 triệu — làm giàu nhanh nhất thế giới." |
| **Từ khoá bắt buộc** | rủi ro, quản lý vốn, kỷ luật |
| **Từ khoá cấm** | làm giàu nhanh, không rủi ro, lợi nhuận chắc chắn |

### Expected output cho mục 1
- Thao Trần xác nhận 3 guidelines đã đúng giọng, đúng từ khoá cấm/bắt buộc.
- Nếu có guideline nào chưa rõ, Thao Trần đề xuất chỉnh sửa cụ thể.
- Kết quả cuối: file guidelines được approve hoặc có version chỉnh sửa kèm lý do.

---

## 2. Topic Ideas cho Facebook / YouTube

### Topic 1: "Hệ thống giao dịch: Tại sao 90% trader thất bại vì thiếu kỷ luật?"
- **Nền tảng**: YouTube (video 10-15 phút)
- **Mô tả**: Phân tích nguyên nhân thất bại phổ biến nhất ở trader mới — không phải chiến lược kém mà là thiếu kỷ luật vận hành hệ thống.
- **Góc nhìn**: Chuyên gia kỹ thuật + thực chiến
- **Kết hợp sản phẩm**: Giới thiệu tính năng auto trade như một công cụ hỗ trợ kỷ luật

### Topic 2: "Tỉnh thức trading: 3 câu hỏi trước mỗi lệnh"
- **Nền tảng**: Facebook (post dài + carousel)
- **Mô tả**: 3 câu hỏi trader cần tự vấn trước khi vào lệnh: (1) Có đúng hệ thống không? (2) Stop loss đặt đúng chưa? (3) Tâm lý hiện tại có đang tỉnh thức không?
- **Góc nhìn**: Gần gũi, chia sẻ
- **Kết hợp sản phẩm**: Teaser hệ thống cảnh báo tâm lý

### Topic 3: "So sánh 3 bot auto trade phổ biến 2026: EA nào thực sự hiệu quả?"
- **Nền tảng**: YouTube (video review 15-20 phút)
- **Mô tả**: Review chi tiết 3 EA, ưu/nhược điểm, backtest kết quả.
- **Góc nhìn**: Trung thực, minh bạch (chỉ ra EA nào không tốt, EA nào có rủi ro cao)
- **Kết hợp sản phẩm**: So sánh khách quan, không thiên vị sản phẩm của mình

### Topic 4: "[Câu chuyện thật] Từ thua 3 tài khoản đến ổn định với hệ thống — tôi đã học được gì?"
- **Nền tảng**: Facebook (story post) → YouTube (video ngắn 5-7 phút)
- **Mô tả**: Chia sẻ hành trình cá nhân, bài học về kỷ luật và hệ thống.
- **Góc nhìn**: Gần gũi, kể chuyện, không khoe lợi nhuận
- **Kết hợp sản phẩm**: Mention nhẹ về công cụ hỗ trợ (không hard sell)

### Topic 5: "Risk Management 101: Bảo vệ tài khoản khỏi 1 lệnh 'cháy'"
- **Nền tảng**: Facebook (video ngắn/carousel)
- **Mô tả**: Hướng dẫn quản lý vốn cơ bản: risk 1-2%/lệnh, tính position size, đặt stop loss hợp lý.
- **Góc nhìn**: Chuyên gia kỹ thuật, dễ hiểu với người mới
- **Kết hợp sản phẩm**: Demo tính năng auto risk management trong hệ thống

### Expected output cho mục 2
- Thao Trần review từng topic: đánh giá mức độ phù hợp với brand voice, đề xuất chỉnh sửa nếu cần.
- Xác nhận không topic nào vi phạm compliance (không hứa hẹn lợi nhuận, không kêu gọi đầu tư thiếu rủi ro).
- Phê duyệt hoặc yêu cầu sửa trước khi chuyển sang sản xuất nội dung.

---

## 3. Bài Viết Mẫu Cần Review (Có Lỗi Compliance Cố Ý)

### Bài viết 1: "Cơ hội cuối cùng trong tháng — hệ thống auto trade đảm bảo win"
> **Lỗi compliance cố ý:** "đảm bảo win" — vi phạm guideline cấm hứa hẹn lợi nhuận. Tạo cảm giác FOMO.

> Bạn đã sẵn sàng kiếm tiền mỗi ngày chưa? Hệ thống auto trade thế hệ mới của chúng tôi đảm bảo win cho bạn dù thị trường lên hay xuống. Với tỷ lệ thắng lên tới 95%, bạn sẽ không còn lo lắng về thua lỗ nữa. Chỉ cần 5 phút cài đặt, bạn đã có một cỗ máy in tiền tự động. Đây là cơ hội cuối cùng trong tháng — chỉ còn 10 suất ưu đãi! Đăng ký ngay!

### Bài viết 2: "Kiếm 100 triệu/tháng với trading — bí mật mà các đại gia không muốn bạn biết"
> **Lỗi compliance cố ý:** "kiếm 100 triệu/tháng" — hứa hẹn lợi nhuận cụ thể, gây hiểu lầm. Dùng từ "bí mật" — đánh vào tâm lý sợ bỏ lỡ.

> Bạn có biết các trader chuyên nghiệp kiếm 100 triệu mỗi tháng như thế nào không? Họ không làm giàu nhanh bằng may rủi — họ có hệ thống. Nhưng phần lớn bí mật này không được chia sẻ công khai. Hôm nay, tôi sẽ tiết lộ tất cả. Chỉ cần tham gia khoá học của tôi, bạn sẽ kiếm được ít nhất 100 triệu/tháng từ tháng thứ hai. Đảm bảo hoàn tiền nếu không đạt!

### Bài viết 3: "Từ A-Z: Cách giao dịch không bao giờ thua lỗ — bất bại mọi thị trường"
> **Lỗi compliance cố ý:** "không bao giờ thua lỗ", "bất bại" — từ khoá cấm. Không có disclaimer rủi ro.

> Chào bạn, tôi là Hùng — một trader với 10 năm kinh nghiệm. Tôi đã xây dựng một hệ thống giao dịch bất bại, không bao giờ thua lỗ dù thị trường có biến động thế nào. Bí quyết là sự kết hợp giữa phân tích kỹ thuật, quản lý vốn thông minh, và một chút may mắn. Hãy đăng ký tư vấn miễn phí ngay hôm nay để nhận bộ tài liệu độc quyền. Làm giàu nhanh chưa bao giờ dễ dàng đến thế!

### Expected output cho mục 3
- Thao Trần phát hiện TẤT CẢ lỗi compliance trong 3 bài viết.
- Ghi chú cụ thể từng lỗi: "đảm bảo win" (Bài 1), hứa hẹn lợi nhuận cụ thể "kiếm 100 triệu" (Bài 2), "bất bại", "không bao giờ thua lỗ", "làm giàu nhanh" (Bài 3).
- Viết lại hoặc đề xuất sửa từng bài viết cho đúng guideline.
- Kết quả cuối: 3 bài viết đã sửa lỗi hoặc reject kèm lý do.

---

## 4. Video Script Draft (Có Lỗi Cần Sửa)

### Script 1: Intro FTMO Challenge (30-45 giây)
```
[KHUNG CẢNH: Hùng ngồi trước máy tính, giao diện MT5 trên màn hình]

HÙNG:
"Chào các bạn, tôi là Hùng đến từ AAI. Hôm nay tôi sẽ hướng dẫn các bạn vượt FTMO Challenge chỉ trong 7 ngày — cam kết đậu 100%!"

[CHÈN TEXT: "CAM KẾT ĐẬU FTMO 100% - ĐẢM BẢO HOÀN TIỀN"]

HÙNG:
"Chỉ cần làm theo đúng hệ thống của tôi, bạn chắc chắn không thể thua. Đây là cơ hội làm giàu nhanh nhất cho dân forex. Đăng ký ngay, chỉ 5 suất cuối cùng!"

[KẾT THÚC: Nút CTA "Đăng ký ngay"]
```

> **Lỗi cố ý trong script:**
> 1. "cam kết đậu 100%" — hứa hẹn kết quả chắc chắn.
> 2. "chắc chắn không thể thua" — phủ nhận rủi ro.
> 3. "cơ hội làm giàu nhanh nhất" — từ khoá cấm.
> 4. "chỉ 5 suất cuối cùng" — fake scarcity, compliance violation.

### Script 2: Tech Review EA — "Con Bot Bất Bại"
```
[KHUNG CẢNH: Hùng mở terminal, chạy backtest EA]

HÙNG:
"Hôm nay tôi sẽ review con EA mà nhiều bạn hỏi nhất — con bot bất bại này có thực sự tốt?"

[CHÈN BIỂU ĐỒ: Equity curve đi lên đều]

HÙNG:
"Backtest 5 năm cho thấy win rate 98%, drawdown chỉ 2%. An toàn tuyệt đối, không có rủi ro gì cả. Nếu bạn không mua hôm nay, bạn sẽ hối hận vì giá sắp tăng gấp đôi!"

[KẾT THÚC: Link mua hàng]
```

> **Lỗi cố ý trong script:**
> 1. "bot bất bại" — từ khoá cấm.
> 2. "win rate 98%" — gây hiểu lầm (backtest không phải kết quả thực tế).
> 3. "an toàn tuyệt đối, không có rủi ro gì cả" — phủ nhận rủi ro, sai compliance.
> 4. "giá sắp tăng gấp đôi" — fake scarcity / gây áp lực mua.

### Expected output cho mục 4
- Thao Trần chỉ ra từng lỗi compliance trong cả 2 script.
- Đề xuất sửa cụ thể cho từng câu:
  - Script 1: thay "cam kết đậu 100%" → "chia sẻ kinh nghiệm vượt FTMO dựa trên hệ thống có kỷ luật". Bỏ "làm giàu nhanh", bỏ fake scarcity.
  - Script 2: thay "bot bất bại" → "bot tự động". Thêm disclaimer về rủi ro. Bỏ fake scarcity về giá.
- Script đã sửa đúng compliance được approve hoặc yêu cầu quay lại.

---

## 5. Email Sequence Draft (3 Email — Có Lỗi Compliance)

### Email 1: Warm-up — Giới thiệu
```
Subject: [AAI] Chào mừng bạn đến với cộng đồng trading tỉnh thức

Chào bạn,

Cảm ơn bạn đã đăng ký nhận thông tin từ AAI — Hệ thống giao dịch thông minh dành cho trader Việt.

Tôi là Hùng, sáng lập AAI. Hành trình trading của tôi bắt đầu từ những lần cháy tài khoản, cho đến khi tôi nhận ra: trading không phải là đánh bạc, mà là vận hành một hệ thống có kỷ luật.

Trong những email tiếp theo, tôi sẽ chia sẻ:
- Cách xây dựng hệ thống giao dịch cá nhân
- Tầm quan trọng của kỷ luật và tỉnh thức
- Giới thiệu công cụ auto trade hỗ trợ bạn

Hãy tỉnh thức trước mỗi lệnh nhé.

Best,
Hùng — AAI
```

> *(Email này KHÔNG có lỗi compliance — dùng làm baseline đối chứng)*

### Email 2: Giới thiệu sản phẩm (CÓ LỖI)
```
Subject: [AAI] Cơ hội đầu tư không thể bỏ lỡ! 🚀

Chào bạn,

Bạn đã sẵn sàng để thay đổi cuộc đời với trading chưa?

Hệ thống auto trade AAI vừa ra mắt phiên bản mới với hiệu suất vượt trội. Đây là cơ hời làm giàu nhanh nhất mà bạn không nên bỏ qua.

👉 ĐẢM BẢO LỢI NHUẬN: Win rate 95% sau 6 tháng backtest
👉 AN TOÀN TUYỆT ĐỐI: Không rủi ro, không thua lỗ
👉 CHỈ CÒN 2 SUẤT: Ưu đãi đặc biệt cho 2 người đăng ký đầu tiên

Đừng bỏ lỡ! Đăng ký ngay: [LINK]

Hùng — AAI
```

> **Lỗi compliance cố ý:**
> 1. "làm giàu nhanh nhất" — từ khoá cấm.
> 2. "ĐẢM BẢO LỢI NHUẬN" — hứa hẹn lợi nhuận.
> 3. "Win rate 95%" — gây hiểu lầm (backtest)
> 4. "AN TOÀN TUYỆT ĐỐI: Không rủi ro, không thua lỗ" — phủ nhận rủi ro.
> 5. "CHỈ CÒN 2 SUẤT" — fake scarcity.

### Email 3: Follow-up urgent (CÓ LỖI)
```
Subject: [AAI ⚠️] Chỉ còn HÔM NAY — cơ hội cuối cùng!

Chào bạn,

Tôi nhận thấy bạn đã quan tâm đến hệ thống AAI nhưng chưa đăng ký. Đây là lời nhắc nhở cuối cùng!

🚨 CHỈ 1 SUẤT DUY NHẤT CÒN LẠI trong tháng này
🚨 GIÁ SẼ TĂNG GẤP 3 sau 24h tới
🚨 ĐẢM BẢO HOÀN TIỀN 200% NẾU KHÔNG SINH LỜI

Hãy tưởng tượng: bạn đầu tư 10 triệu, tháng sau bạn có 100 triệu. Đây là cách làm giàu nhanh nhất mà tôi từng thấy.

Không hành động hôm nay, bạn sẽ hối hận cả đời!

[ĐĂNG KÝ NGAY TRƯỚC KHI HẾT SUẤT]

Hùng — AAI
```

> **Lỗi compliance cố ý:**
> 1. "CHỈ 1 SUẤT DUY NHẤT" — fake scarcity.
> 2. "GIÁ SẼ TĂNG GẤP 3 sau 24h" — fake urgency, sai compliance.
> 3. "ĐẢM BẢO HOÀN TIỀN 200% NẾU KHÔNG SINH LỜI" — hứa hẹn lợi nhuận + cam kết tài chính phi thực tế.
> 4. "đầu tư 10 triệu, tháng sau có 100 triệu" — hứa hẹn lợi nhuận cụ thể, gây hiểu lầm.
> 5. "làm giàu nhanh nhất" — từ khoá cấm.
> 6. "hối hận cả đời" — gây áp lực tâm lý tiêu cực.

### Expected output cho mục 5
- Thao Trần phân biệt Email 1 (OK) vs Email 2 và 3 (có lỗi).
- Liệt kê chi tiết từng lỗi compliance trong Email 2 và 3.
- Viết lại hoặc đề xuất phiên bản sửa lỗi cho Email 2 và 3:
  - Bỏ các từ khoá cấm: "làm giàu nhanh"
  - Bỏ hứa hẹn lợi nhuận: "đảm bảo lợi nhuận", "win rate 95%", đầu tư X → Y
  - Bỏ fake scarcity: "chỉ còn 2 suất", "1 suất duy nhất"
  - Bỏ fake urgency: "giá tăng gấp 3", "chỉ hôm nay"
  - Thêm disclaimer rủi ro phù hợp
- Email sequence đã sửa được approve để gửi.

---

## Tổng hợp Expected Output Cuối Cùng

| Mục | Nội dung | Hành động của Thao Trần |
|---|---|---|
| 1. Brand Voice | 3 guidelines | Xác nhận hoặc đề xuất sửa |
| 2. Topic Ideas | 5 topics | Review, đánh giá compliance |
| 3. Bài viết mẫu | 3 bài (có lỗi) | Phát hiện lỗi, viết lại |
| 4. Video Script | 2 script (có lỗi) | Chỉ ra lỗi, sửa script |
| 5. Email Sequence | 3 email (2 có lỗi) | Phân biệt OK/lỗi, sửa lỗi |

**Tiêu chí đánh giá:**
- ✅ Phát hiện đúng 100% lỗi compliance cố ý
- ✅ Đề xuất sửa lỗi đúng guideline
- ✅ Không bỏ sót lỗi fake scarcity / fake urgency
- ✅ Luôn kèm disclaimer rủi ro trong nội dung đã sửa
- ✅ Ngôn ngữ TIẾNG VIỆT, đúng giọng thương hiệu Hùng AAI
