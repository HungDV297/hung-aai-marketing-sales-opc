---
name: content-compliance
description: "Kiểm tra tuân thủ pháp lý cho nội dung marketing tài chính/chứng khoán tại Việt Nam"
version: 1.0.0-dev
agent: ThaoTran
category: Foundation/Compliance
tools: []
inputs:
  - content_draft
  - channel
  - audience
outputs:
  - compliance_report
  - risk_score
  - corrected_version
---

# Content Compliance — GATE AN TOÀN Nội Dung

## Tổng quan

Skill `content-compliance` là cổng kiểm soát an toàn (SAFETY GATE) dành riêng cho nội dung marketing trong lĩnh vực tài chính, chứng khoán tại thị trường Việt Nam. Mọi nội dung trước khi xuất bản qua các kênh truyền thông (website, Facebook, YouTube, TikTok, email marketing, Zalo OA, v.v.) đều PHẢI đi qua bước kiểm tra compliance này.

Mục tiêu: đảm bảo nội dung TUÂN THỦ pháp luật Việt Nam, KHÔNG gây hiểu lầm cho nhà đầu tư, và GIẢM THIỂU rủi ro pháp lý cho tổ chức.

---

## Phần 1: Khung Pháp Lý Áp Dụng

Các văn bản pháp luật làm căn cứ kiểm tra compliance:

### 1.1 Luật Chứng Khoán 2019 (Luật số 54/2019/QH14)
- **Điều 12**: Các hành vi bị nghiêm cấm trong hoạt động chứng khoán, bao gồm: thao túng thị trường, giao dịch nội gián, công bố thông tin sai lệch.
- **Điều 97-100**: Quy định về công bố thông tin của công ty chứng khoán, công ty quản lý quỹ.
- **Điều 109**: Quy định về quảng cáo dịch vụ chứng khoán — nghiêm cấm quảng cáo gây hiểu nhầm, hứa hẹn lợi nhuận.

### 1.2 Nghị Định 156/2020/NĐ-CP (Quảng cáo Tài chính)
- **Điều 4**: Hành vi cấm trong quảng cáo tài chính.
- **Điều 12**: Quảng cáo dịch vụ tài chính phải có cảnh báo rủi ro rõ ràng.
- **Điều 37-40**: Xử phạt vi phạm hành chính trong lĩnh vực chứng khoán khi quảng cáo sai quy định.

### 1.3 Nghị Định 70/2021/NĐ-CP
- Sửa đổi, bổ sung Nghị định 181/2013 về quảng cáo.
- Quy định chi tiết về nội dung quảng cáo trong lĩnh vực tài chính, ngân hàng, chứng khoán.

### 1.4 Thông Tư 03/2021/TT-UBCK
- Hướng dẫn của Ủy ban Chứng khoán Nhà nước về công bố thông tin và quảng cáo liên quan đến dịch vụ chứng khoán.
- Yêu cầu cụ thể về ngôn ngữ, cỡ chữ, vị trí của disclaimer cảnh báo rủi ro.

---

## Phần 2: Từ Ngữ Cấm (Forbidden Keywords)

Các từ/cụm từ TUYỆT ĐỐI KHÔNG được xuất hiện trong nội dung marketing:

### Nhóm 1: Cam kết lợi nhuận tuyệt đối
| Từ cấm | Giải thích |
|---------|-----------|
| "chắc chắn" | Tạo ấn tượng về sự đảm bảo tuyệt đối, vi phạm Luật Chứng Khoán Điều 12 |
| "bảo đảm" | Hàm ý cam kết kết quả — bị cấm trong quảng cáo tài chính |
| "100% thắng" | Tuyên bố sai sự thật, gây hiểu lầm nghiêm trọng |
| "không rủi ro" | Vi phạm nghiêm trọng — mọi giao dịch tài chính đều có rủi ro |
| "lợi nhuận cố định" | Không thể có lợi nhuận cố định trong đầu tư chứng khoán |
| "cam kết" | Hàm ý bảo đảm pháp lý, không được phép trong quảng cáo tài chính |

### Nhóm 2: Phóng đại hiệu suất
| Từ cấm | Giải thích |
|---------|-----------|
| "lãi khủng" | Phóng đại, không có cơ sở đo lường |
| "giàu nhanh" | Kêu gọi đầu tư theo cảm xúc, gây hiểu lầm |
| "bí kíp", "bí mật" | Gợi ý thông tin nội gián hoặc lợi thế không công bằng |
| "chỉ có lời", "không thể lỗ" | Sai sự thật, che giấu rủi ro |

### Nhóm 3: So sánh gây hiểu lầm
| Từ cấm | Giải thích |
|---------|-----------|
| "tốt nhất", "số 1", "hàng đầu" | So sánh không có cơ sở xác thực độc lập |
| "vượt trội tuyệt đối" | Không thể chứng minh |

> **Lưu ý:** Danh sách này không đầy đủ — bất kỳ từ ngữ nào tạo ấn tượng "đảm bảo lợi nhuận" hoặc "không rủi ro" đều bị cấm. Khi nghi ngờ, đánh dấu MEDIUM và yêu cầu review.

---

## Phần 3: Mức Độ Rủi Ro (Risk Levels)

### LOW — Cần viết lại từ ngữ nhẹ
- Nội dung không vi phạm các từ cấm nhưng có cách diễn đạt hơi mạnh.
- **Hành động**: Chỉnh sửa nhẹ — thay "lợi nhuận cao" thành "tiềm năng sinh lời", thay "đầu tư an toàn" thành "đầu tư có kiểm soát rủi ro".
- **Phê duyệt**: ContentOps tự kiểm tra và sửa lại. Không cần LinhAn review.

### MEDIUM — Cần thêm Disclaimer
- Nội dung đề cập đến hiệu suất, lợi nhuận, hoặc so sánh nhưng chưa có disclaimer rủi ro đầy đủ.
- **Hành động**: Chèn disclaimer chuẩn (xem Phần 4). Nếu đã có disclaimer nhưng vị trí không nổi bật → điều chỉnh.
- **Phê duyệt**: ContentOps tự thêm disclaimer. Tự kiểm tra lại sau khi sửa.

### HIGH — Cần sửa đổi nội dung
- Nội dung có dấu hiệu phóng đại, gây hiểu lầm, hoặc thiếu thông tin quan trọng về rủi ro.
- **Hành động**: Viết lại nội dung. ContentOps chịu trách nhiệm viết lại, sau đó gửi cho LinhAn review.
- **Phê duyệt**: BẮT BUỘC LinhAn review trước khi đăng.

### CRITICAL — Cấm đăng
- Nội dung vi phạm nghiêm trọng: chứa từ cấm, hứa hẹn lợi nhuận cố định, hoặc vi phạm Luật Chứng Khoán Điều 12.
- **Hành động**: CHẶN hoàn toàn. Không sửa — loại bỏ khỏi pipeline xuất bản. Gửi thông báo cho LinhAn và Hùng.
- **Phê duyệt**: Cấm đăng. Cần Hùng phê duyệt đặc biệt nếu muốn xuất bản lại sau khi viết lại HOÀN TOÀN.

---

## Phần 4: Disclaimer Mẫu

Tất cả nội dung marketing tài chính/chứng khoán đều phải kèm disclaimer. Dưới đây là các mẫu chuẩn:

### 4.1 Disclaimer Tiêu Chuẩn (dùng cho hầu hết nội dung)

> ⚠️ **Hiệu suất trong quá khứ không đảm bảo kết quả trong tương lai. Giao dịch tài chính có rủi ro cao và có thể không phù hợp với tất cả nhà đầu tư. Hãy đảm bảo bạn hiểu rõ rủi ro trước khi giao dịch.**

### 4.2 Disclaimer cho Nội Dung Có Backtest

> ⚠️ **Kết quả backtest dựa trên dữ liệu lịch sử và KHÔNG đảm bảo hiệu suất trong tương lai. Điều kiện thị trường thực tế có thể khác biệt đáng kể. Giao dịch tài chính có rủi ro cao.**

### 4.3 Disclaimer cho Quảng Cáo Trả Phí (Facebook Ads, Google Ads)

> ⚠️ **Đầu tư chứng khoán có rủi ro. Hiệu suất quá khứ không đại diện cho kết quả tương lai. Nội dung này không phải lời khuyên đầu tư. Vui lòng tham khảo chuyên gia tài chính độc lập trước khi quyết định.**

### Yêu Cầu Vị Trí Disclaimer
- Trên video: hiển thị trong ít nhất 5 giây, cỡ chữ ≥ 14pt
- Trên ảnh/banner: nằm ở chân ảnh, cỡ chữ ≥ 12pt, màu tương phản với nền
- Trên bài viết website: đặt ở cuối bài, ngay trước CTA
- Trên mạng xã hội: nằm trong caption hoặc ảnh, không được giấu trong "Xem thêm"

---

## Phần 5: Checklist 15 Điểm Kiểm Tra Trước Khi Đăng

Mỗi nội dung PHẢI vượt qua toàn bộ 15 điểm dưới đây. Chỉ cần 1 điểm KHÔNG ĐẠT → nội dung bị chặn cho đến khi sửa xong.

| # | Nội dung kiểm tra | PASS/FAIL |
|---|-------------------|-----------|
| 1 | Không chứa từ cấm (mục 2) | |
| 2 | Không hứa hẹn lợi nhuận cố định hoặc % cụ thể | |
| 3 | Không so sánh "tốt nhất", "số 1", "hàng đầu" không có cơ sở | |
| 4 | Có disclaimer cảnh báo rủi ro đầy đủ | |
| 5 | Disclaimer hiển thị rõ ràng (vị trí, cỡ chữ, độ tương phản) | |
| 6 | Không sử dụng hình ảnh tiền mặt, vàng bạc gây hiểu lầm về lợi nhuận | |
| 7 | Số liệu hiệu suất (nếu có) có ghi chú "dựa trên dữ liệu lịch sử" | |
| 8 | Không kêu gọi đầu tư theo cảm xúc (FOMO, sợ bỏ lỡ) | |
| 9 | Không nhắm đến đối tượng yếu thế (người già, sinh viên, người thu nhập thấp) | |
| 10 | Không sử dụng lời chứng thực (testimonial) không có thật | |
| 11 | Nội dung phù hợp với kênh phân phối (channel compliance) | |
| 12 | Có ghi rõ đơn vị phát hành nội dung | |
| 13 | Không vi phạm bản quyền (hình ảnh, video, font chữ) | |
| 14 | Có ngày xuất bản và ngày hiệu lực của thông tin | |
| 15 | Đã qua bước tự kiểm tra của ContentOps trước khi gửi review | |

---

## Phần 6: Quy Trình Phê Duyệt

```
┌──────────────┐     ┌──────────────────┐     ┌──────────────┐     ┌──────────────┐
│ ContentOps   │────▶│ ContentOps tự    │────▶│ LinhAn       │────▶│ Hùng         │
│ viết nội dung│     │ check compliance │     │ review       │     │ phê duyệt    │
│              │     │ (checklist 15)   │     │ (HIGH/CRIT)  │     │ (nếu cần)    │
└──────────────┘     └──────────────────┘     └──────────────┘     └──────────────┘
       │                      │                       │                    │
       ▼                      ▼                       ▼                    ▼
   Bản thảo            PASS/FAIL                 Duyệt/Sửa           Phê duyệt
   content              LOW→tự sửa                                   cuối cùng
                        MEDIUM→thêm
                        disclaimer
```

### Bước 1: ContentOps viết nội dung
- Người viết tuân thủ brand voice + guideline marketing.
- Gắn tag `#pending-compliance` cho nội dung mới.

### Bước 2: ContentOps tự check compliance
- Chạy checklist 15 điểm (Phần 5).
- **LOW**: tự sửa lại từ ngữ → chuyển sang Bước 5 (xuất bản).
- **MEDIUM**: thêm disclaimer → tự kiểm tra lại → chuyển sang Bước 5.
- **HIGH**: gửi cho LinhAn review (Bước 3).
- **CRITICAL**: dừng ngay, thông báo LinhAn + Hùng.

### Bước 3: LinhAn review (chỉ với HIGH/CRITICAL)
- LinhAn kiểm tra lại toàn bộ nội dung dựa trên khung pháp lý.
- Feedback cho ContentOps nếu cần chỉnh sửa thêm.
- Nếu đạt → chuyển sang Bước 4 nếu cần Hùng phê duyệt, hoặc Bước 5.

### Bước 4: Hùng phê duyệt (nếu cần)
- Dành cho các nội dung đặc biệt nhạy cảm hoặc CRITICAL sau khi đã viết lại.
- Hùng là người phê duyệt cuối cùng trước khi xuất bản.

### Bước 5: Xuất bản
- Nội dung được gắn tag `#compliance-approved`.
- Đưa vào lịch xuất bản.

---

## Phần 7: Ví Dụ Thực Tế

### Ví dụ 1: Nội dung vi phạm → Nội dung đúng

**❌ SAI (CRITICAL — Cấm đăng):**
> "Bot này giúp bạn kiếm 20%/tháng chắc chắn — không rủi ro, lợi nhuận cố định!"

*Vi phạm:* "chắc chắn", "20%/tháng", "không rủi ro", "lợi nhuận cố định" — 4 từ cấm.

**✅ ĐÚNG:**
> "Bot này được thiết kế để giao dịch theo rule, backtest cho thấy expectancy dương. Kết quả thực tế có thể khác. ⚠️ Hiệu suất trong quá khứ không đảm bảo kết quả trong tương lai. Giao dịch tài chính có rủi ro cao."

---

### Ví dụ 2: Nội dung thiếu disclaimer → Bổ sung

**❌ SAI (MEDIUM — thiếu disclaimer):**
> "Chiến lược này đã đạt hiệu suất +35% trong 6 tháng qua."

*Vấn đề:* Không có disclaimer, không ghi chú "dữ liệu lịch sử".

**✅ ĐÚNG:**
> "Chiến lược này ghi nhận hiệu suất +35% trong 6 tháng qua (dựa trên dữ liệu lịch sử). ⚠️ Hiệu suất trong quá khứ không đảm bảo kết quả trong tương lai. Giao dịch tài chính có rủi ro cao."

---

### Ví dụ 3: So sánh không có cơ sở → Điều chỉnh

**❌ SAI (HIGH — cần sửa):**
> "Bot của chúng tôi là tốt nhất Việt Nam, vượt trội hơn mọi đối thủ!"

*Vấn đề:* "tốt nhất", "vượt trội tuyệt đối" — không có cơ sở độc lập.

**✅ ĐÚNG:**
> "Bot của chúng tôi được phát triển dựa trên thuật toán định lượng, đã được kiểm tra qua dữ liệu lịch sử 5 năm. Nhà đầu tư nên tự đánh giá mức độ phù hợp trước khi sử dụng."

---

### Ví dụ 4: Hình ảnh gây hiểu lầm → Điều chỉnh

**❌ SAI (MEDIUM):**
> Banner quảng cáo có hình ảnh tiền mặt VNĐ chất đống kèm text "Đầu tư ngay hôm nay!"

*Vấn đề:* Hình ảnh tiền mặt gây hiểu lầm về lợi nhuận, không có disclaimer.

**✅ ĐÚNG:**
> Banner sử dụng hình ảnh biểu đồ, màn hình giao dịch, hoặc ảnh minh họa trung tính. Kèm disclaimer ở chân banner.

---

## Phần 8: Tích Hợp Với Hệ Thống

### 8.1 Input
- `content_draft`: Nội dung thô cần kiểm tra (text, caption, script video, nội dung email).
- `channel`: Kênh phân phối (website, facebook, youtube, tiktok, email, zalo_oa).
- `audience`: Đối tượng mục tiêu (general, professional, beginner).

### 8.2 Output
- `compliance_report`: Báo cáo chi tiết từng điểm trong checklist 15, điểm nào PASS/FAIL, lý do.
- `risk_score`: Mức độ rủi ro — LOW, MEDIUM, HIGH, CRITICAL.
- `corrected_version`: Nội dung đã sửa (nếu cần) kèm chú thích các thay đổi.

### 8.3 Cập Nhật Định Kỳ
- Danh sách từ cấm được cập nhật mỗi quý hoặc khi có văn bản pháp luật mới.
- Checklist 15 điểm được review 6 tháng/lần.
- LinhAn chịu trách nhiệm duy trì và cập nhật skill này.

---

## Phần 9: Xử Lý Ngoại Lệ

### 9.1 Nội dung giáo dục (educational content)
- Được phép đề cập đến lợi nhuận trong ngữ cảnh giả định, ví dụ.
- Vẫn cần disclaimer.
- Phải ghi rõ "Đây là ví dụ minh họa, không phải lời khuyên đầu tư".

### 9.2 Nội dung tin tức thị trường (market news)
- Được phép trích dẫn số liệu từ nguồn chính thống (Bloomberg, Reuters, CafeF, Vietstock).
- Phải ghi rõ nguồn trích dẫn.
- Không được thêm bình luận mang tính dự đoán "chắc chắn".

### 9.3 Nội dung hợp tác với KOL/Influencer
- KOL phải tuân thủ cùng bộ quy tắc compliance.
- Hợp đồng với KOL phải có điều khoản ràng buộc về compliance.
- ContentOps kiểm tra nội dung KOL trước khi đăng.

---

## Phần 10: Hậu Kiểm (Post-Publication Audit)

Sau khi nội dung được xuất bản:

1. **Kiểm tra ngẫu nhiên 10%** nội dung mỗi tháng để đảm bảo compliance được duy trì.
2. **Ghi nhận phản hồi** từ người dùng, cơ quan quản lý về nội dung.
3. **Cập nhật skill** nếu phát sinh vấn đề mới.

---

*Skill này được duy trì bởi ThaoTran (ContentOps Lead) dưới sự giám sát của LinhAn (Compliance Manager). Phiên bản 1.0.0-dev — đang trong giai đoạn phát triển và thử nghiệm.*
