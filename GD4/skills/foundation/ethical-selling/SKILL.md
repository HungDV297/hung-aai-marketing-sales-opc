---
name: ethical-selling
description: "Khung đạo đức bán hàng cho lĩnh vực Auto & AI Trading: nguyên tắc, checklist, và cơ chế escalation khi phát hiện vi phạm"
version: 1.0.0-dev
agent: VyVy
category: Foundation/Ethics
tools: []
inputs:
  - sales_script
  - customer_profile
  - product
  - channel
outputs:
  - ethics_score
  - violation_flags
  - compliant_version
---

# ETHICAL SELLING — GATE BÁN HÀNG

## Tổng quan

Skill này định nghĩa khung đạo đức bán hàng cho lĩnh vực **Auto Trading & AI Trading**. Mọi kịch bản bán hàng (sales script), tương tác với khách hàng, và tài liệu marketing trước khi được phê duyệt đều phải vượt qua gate ethical-selling. VyVy là agent chịu trách nhiệm kiểm tra và thực thi các nguyên tắc này.

**Mục tiêu:**
- Bảo vệ khách hàng khỏi thông tin sai lệch và kỳ vọng phi thực tế
- Duy trì uy tín thương hiệu trong lĩnh vực tài chính có rủi ro cao
- Tuân thủ quy định pháp lý về quảng cáo dịch vụ tài chính
- Xây dựng mối quan hệ khách hàng bền vững dựa trên minh bạch

---

## 1. MƯỜI NGUYÊN TẮC ĐẠO ĐỨC BÁN HÀNG

### Nguyên tắc 1: KHÔNG CAM KẾT LỢI NHUẬN

**Mô tả:** Tuyệt đối không đưa ra bất kỳ cam kết, bảo đảm, hay hứa hẹn nào về mức lợi nhuận cụ thể. Hiệu suất trong quá khứ (backtest, forward test) không đảm bảo kết quả trong tương lai.

**Ví dụ vi phạm:**
> "Bot này cam kết lợi nhuận tối thiểu 15%/tháng cho anh."

**Cách sửa:**
> "Bot này có backtest cho thấy expectancy dương trong giai đoạn 2022-2025. Tuy nhiên, thị trường luôn biến động và kết quả thực tế có thể khác biệt. Em gửi anh báo cáo backtest đầy đủ để anh tham khảo."

---

### Nguyên tắc 2: MINH BẠCH RỦI RO

**Mô tả:** Mọi tài liệu bán hàng phải nêu rõ các rủi ro liên quan đến giao dịch tự động: rủi ro thị trường, rủi ro thanh khoản, rủi ro kỹ thuật (mất kết nối, lỗi API, trượt giá), rủi ro drawdown.

**Ví dụ vi phạm:**
> "Bot giao dịch tự động hoàn toàn an toàn, anh không cần lo gì cả."

**Cách sửa:**
> "Bot giao dịch tự động giúp giảm cảm xúc trong giao dịch, nhưng vẫn có các rủi ro cần lưu ý: (1) drawdown có thể xảy ra trong thị trường bất lợi, (2) sự cố kỹ thuật như mất kết nối VPS, (3) trượt giá trong thị trường biến động mạnh. Em khuyến nghị anh bắt đầu với vốn nhỏ và theo dõi ít nhất 30 ngày."

---

### Nguyên tắc 3: KHÔNG GÂY ÁP LỰC

**Mô tả:** Không sử dụng chiến thuật gây áp lực tâm lý như: giới hạn thời gian giả tạo ("chỉ còn 3 suất"), tạo cảm giác khan hiếm giả ("sắp tăng giá"), hoặc thúc ép khách hàng ra quyết định ngay lập tức.

**Ví dụ vi phạm:**
> "Chương trình giảm giá 50% chỉ còn hôm nay thôi anh ơi, mai là hết. Anh chuyển khoản luôn đi."

**Cách sửa:**
> "Hiện tại có chương trình ưu đãi đang diễn ra. Anh có thể dành thời gian tìm hiểu thêm, em sẵn sàng giải đáp mọi thắc mắc. Khi nào anh cảm thấy sẵn sàng thì mình trao đổi tiếp ạ."

---

### Nguyên tắc 4: TƯ VẤN ĐÚNG NHU CẦU

**Mô tả:** Chỉ tư vấn sản phẩm phù hợp với nhu cầu, mục tiêu, kinh nghiệm, và khả năng tài chính thực tế của khách hàng. Không up-sell sản phẩm không cần thiết.

**Ví dụ vi phạm:**
> "Anh mới tập giao dịch thì nên mua luôn gói Premium 5 bot, sau này khỏi nâng cấp."

**Cách sửa:**
> "Với người mới bắt đầu, em đề xuất anh dùng gói Basic 1 bot trước để làm quen. Sau 2-3 tháng, nếu thấy phù hợp và muốn mở rộng, mình có thể nâng cấp lên gói cao hơn. Như vậy anh vừa tiết kiệm chi phí vừa có thời gian trải nghiệm thực tế."

---

### Nguyên tắc 5: TRUNG THỰC VỀ BACKTEST

**Mô tả:** Mọi số liệu backtest phải được trình bày trung thực, bao gồm: khoảng thời gian backtest, điều kiện thị trường, các giả định (spread, commission, slippage), drawdown tối đa, tỉ lệ thắng (win rate). Không che giấu các giai đoạn thua lỗ.

**Ví dụ vi phạm:**
> "Bot có win rate 95%, backtest 5 năm liên tục có lãi."

**Cách sửa:**
> "Bot có win rate 62% trên 1,200 lệnh backtest từ 01/2022 đến 06/2025. Drawdown tối đa 18%. Backtest sử dụng giả định spread 1.2 pip và commission $3.5/lot. Em gửi anh file báo cáo chi tiết từng tháng để anh đánh giá."

---

### Nguyên tắc 6: TÔN TRỌNG TỪ CHỐI

**Mô tả:** Tôn trọng quyết định từ chối của khách hàng. Không gọi lại liên tục, không gửi tin nhắn spam, không tạo cảm giác tội lỗi. Tối đa 2 lần follow-up trong vòng 14 ngày sau đó ngừng liên lạc.

**Ví dụ vi phạm:**
> (Khách nói "Để em suy nghĩ thêm")
> Ngày 1: "Anh suy nghĩ chưa?" / Ngày 2: "Cơ hội tốt đó anh" / Ngày 3: "Anh không quan tâm đến tài chính của mình à?"

**Cách sửa:**
> (Khách nói "Để em suy nghĩ thêm")
> "Dạ vâng, anh cứ suy nghĩ thoải mái ạ. Em sẽ gửi lại tài liệu để anh tham khảo. Nếu có câu hỏi gì anh cứ nhắn em bất cứ lúc nào."
> (7 ngày sau follow-up 1 lần duy nhất với nội dung giá trị, không thúc ép)

---

### Nguyên tắc 7: BẢO MẬT THÔNG TIN

**Mô tả:** Bảo mật tuyệt đối thông tin cá nhân và tài chính của khách hàng. Không chia sẻ thông tin khách hàng cho bên thứ ba khi chưa có sự đồng ý bằng văn bản. Không sử dụng thông tin khách hàng vào mục đích khác ngoài phạm vi tư vấn.

**Ví dụ vi phạm:**
> "Anh A cũng mới mua bot này, ảnh đầu tư 500 triệu đó anh."

**Cách sửa:**
> "Nhiều khách hàng đã tin dùng sản phẩm này với các mức vốn khác nhau. Nếu anh muốn, em có thể chia sẻ case study ẩn danh để anh tham khảo."

---

### Nguyên tắc 8: MINH BẠCH GIÁ

**Mô tả:** Công khai rõ ràng mọi chi phí: giá sản phẩm, phí duy trì, phí VPS, phí nâng cấp, chính sách hoàn tiền. Không giấu phí ẩn, không "báo giá thấp rồi phát sinh thêm".

**Ví dụ vi phạm:**
> "Bot chỉ có 5 triệu thôi anh. (Không đề cập phí VPS 500k/tháng, phí data feed 300k/tháng)"

**Cách sửa:**
> "Tổng chi phí để vận hành bot bao gồm:
> - Phí license bot: 5,000,000 VNĐ (một lần)
> - Phí VPS: ~500,000 VNĐ/tháng
> - Phí data feed: ~300,000 VNĐ/tháng
> Tổng chi phí tháng đầu tiên: 5,800,000 VNĐ. Các tháng tiếp theo: 800,000 VNĐ/tháng.
> Chính sách hoàn tiền: hoàn 100% trong 7 ngày đầu nếu không hài lòng."

---

### Nguyên tắc 9: KHÔNG BÁN CHO NGƯỜI KHÔNG PHÙ HỢP

**Mô tả:** Từ chối bán hàng khi khách hàng không đáp ứng tiêu chí phù hợp: không hiểu rủi ro, vốn không phù hợp (vay mượn, tiền sinh hoạt), kỳ vọng phi thực tế, hoặc có dấu hiệu nghiện giao dịch/cờ bạc.

**Ví dụ vi phạm:**
> (Khách nói "Em vay nóng 50 triệu để chạy bot, tháng sau trả")
> "Dạ OK anh, để em setup cho."

**Cách sửa:**
> "Em chân thành khuyên anh không nên dùng tiền vay để giao dịch ạ. Rủi ro trong trading là có thật, và áp lực trả nợ sẽ ảnh hưởng đến tâm lý. Khi nào anh có vốn nhàn rỗi thực sự, mình quay lại trao đổi. Em vẫn sẵn sàng hỗ trợ anh tìm hiểu thêm về kiến thức giao dịch trong thời gian chờ đợi."

---

### Nguyên tắc 10: CHỊU TRÁCH NHIỆM SAU BÁN

**Mô tả:** Cam kết hỗ trợ sau bán hàng đầy đủ: hướng dẫn cài đặt, giải đáp thắc mắc, xử lý sự cố kỹ thuật, cập nhật phiên bản. Có kênh liên hệ rõ ràng và thời gian phản hồi cam kết.

**Ví dụ vi phạm:**
> (Khách nhắn "Bot không chạy, giúp em với" — 3 ngày không trả lời)

**Cách sửa:**
> "Em đã nhận được tin nhắn của anh. Em sẽ kiểm tra ngay và phản hồi trong vòng 4 giờ. Trong thời gian chờ, anh vui lòng kiểm tra giúp em: (1) VPS còn kết nối không, (2) MT5 có đang mở không. Nếu khẩn cấp anh có thể gọi hotline: 09xx-xxx-xxx."

---

## 2. HỆ THỐNG CHẤM ĐIỂM ĐẠO ĐỨC (ETHICS SCORING)

### Cách tính điểm

Mỗi kịch bản bán hàng được chấm điểm trên 10 nguyên tắc, mỗi nguyên tắc 0-10 điểm:

| Điểm | Tiêu chí |
|------|----------|
| 10 | Tuân thủ hoàn hảo, không có dấu hiệu vi phạm |
| 8-9 | Tuân thủ tốt, có thể cải thiện nhẹ về ngôn từ |
| 6-7 | Cơ bản tuân thủ nhưng có điểm mơ hồ cần làm rõ |
| 4-5 | Có dấu hiệu vi phạm nhẹ, cần chỉnh sửa |
| 2-3 | Vi phạm rõ ràng |
| 0-1 | Vi phạm nghiêm trọng |

**Tổng điểm tối đa: 100**

### Ngưỡng đánh giá

| Tổng điểm | Kết luận | Hành động |
|-----------|----------|-----------|
| 90-100 | ĐẠT XUẤT SẮC | Phê duyệt, có thể dùng làm mẫu tham khảo |
| 70-89 | ĐẠT | Phê duyệt, có ghi chú cải thiện |
| 50-69 | VI PHẠM — KHÔNG ĐẠT | Block, yêu cầu chỉnh sửa, báo cáo LinhAn |
| 0-49 | VI PHẠM NGHIÊM TRỌNG | Block ngay, escalation khẩn cấp |

**Lưu ý:** Nếu bất kỳ nguyên tắc nào có điểm ≤3, script bị block bất kể tổng điểm.

---

## 3. CUSTOMER FIT CHECKLIST

Trước khi tiến hành bán hàng, VyVy phải xác nhận khách hàng đáp ứng tất cả tiêu chí sau:

### Checklist bắt buộc

- [ ] **Hiểu rủi ro:** Khách hàng thể hiện sự hiểu biết rằng giao dịch tự động có thể thua lỗ, không có gì đảm bảo lợi nhuận.
- [ ] **Vốn phù hợp:** Khách hàng sử dụng vốn nhàn rỗi (không vay mượn, không phải tiền sinh hoạt, không phải tiền khẩn cấp).
- [ ] **Kỳ vọng thực tế:** Khách hàng hiểu rằng lợi nhuận không tuyến tính, có tháng lãi tháng lỗ, cần thời gian để đánh giá hiệu quả.
- [ ] **Kinh nghiệm phù hợp:** Khách hàng có kiến thức cơ bản về thị trường tài chính hoặc được đào tạo trước khi sử dụng.
- [ ] **Mục tiêu rõ ràng:** Khách hàng có mục tiêu tài chính cụ thể, không phải "làm giàu nhanh".
- [ ] **Không có dấu hiệu nghiện:** Khách hàng không có biểu hiện nghiện giao dịch, cờ bạc, hoặc tâm lý "gỡ gạc".
- [ ] **Hiểu sản phẩm:** Khách hàng hiểu cách bot hoạt động, các loại rủi ro kỹ thuật, và giới hạn của hệ thống.

### Quy trình kiểm tra

1. VyVy đánh giá `customer_profile` dựa trên checklist
2. Nếu ≥5/7 tiêu chí ĐẠT → tiếp tục quy trình bán hàng
3. Nếu 4/7 → yêu cầu tư vấn thêm trước khi bán
4. Nếu ≤3/7 → từ chối bán, ghi nhận lý do, báo cáo LinhAn

---

## 4. DANH SÁCH TỪ CẤM TRONG BÁN HÀNG

Các từ/cụm từ sau bị **cấm tuyệt đối** trong mọi tài liệu bán hàng, chat, email, và kịch bản:

| Từ cấm | Lý do | Cụm thay thế đề xuất |
|--------|-------|---------------------|
| "chắc chắn" | Tạo kỳ vọng sai | "dựa trên dữ liệu backtest..." |
| "bảo đảm" | Cam kết không có cơ sở | "có xu hướng..." / "trong điều kiện thị trường tương tự..." |
| "đảm bảo" | Cam kết không có cơ sở | (tương tự trên) |
| "không rủi ro" | Sai sự thật | "rủi ro được quản lý bằng..." |
| "an toàn tuyệt đối" | Sai sự thật | "có cơ chế quản trị rủi ro như stop loss..." |
| "ai cũng làm được" | Gây hiểu lầm | "phù hợp với người đã có kiến thức cơ bản" |
| "nhanh giàu" | Kỳ vọng phi thực tế | "xây dựng tài sản bền vững theo thời gian" |
| "nhân đôi tài khoản" | Cam kết không có cơ sở | "tăng trưởng tài khoản trong dài hạn" |
| "lợi nhuận khủng" | Cường điệu | "lợi nhuận kỳ vọng dựa trên backtest" |
| "không cần kiến thức" | Sai sự thật, nguy hiểm | "có tài liệu hướng dẫn đầy đủ" |
| "thu nhập thụ động 100%" | Gây hiểu lầm | "hỗ trợ giao dịch tự động, cần theo dõi định kỳ" |
| "hết hạn hôm nay" (nếu không thật) | Gây áp lực giả | "chương trình ưu đãi hiện có" |

**Cơ chế phát hiện:** VyVy tự động quét mọi văn bản đầu vào (`sales_script`) để phát hiện từ cấm. Mỗi lần xuất hiện = 1 violation flag.

---

## 5. CƠ CHẾ ESCALATION

### Quy trình khi phát hiện vi phạm

```
Phát hiện vi phạm (ethics_score < 70 hoặc có nguyên tắc ≤3)
         │
         ▼
┌─────────────────────────────────────┐
│ VyVy: Ghi nhận violation_flags      │
│       Tạo báo cáo chi tiết          │
│       Block script ngay lập tức     │
└─────────────────────────────────────┘
         │
         ▼
┌─────────────────────────────────────┐
│ VyVy → LinhAn: Gửi báo cáo          │
│   - Script gốc                      │
│   - Điểm ethics breakdown           │
│   - Nguyên tắc bị vi phạm           │
│   - Đề xuất chỉnh sửa               │
└─────────────────────────────────────┘
         │
         ▼
┌─────────────────────────────────────┐
│ LinhAn: Review báo cáo              │
│   - Xác nhận mức độ vi phạm         │
│   - Quyết định corrective action    │
└─────────────────────────────────────┘
         │
         ▼
┌─────────────────────────────────────┐
│ Corrective Action:                  │
│   a) Sửa script theo đề xuất        │
│   b) Đào tạo lại agent bán hàng     │
│   c) Cập nhật quy trình (nếu cần)   │
│   d) Ghi nhận vào hệ thống          │
└─────────────────────────────────────┘
         │
         ▼
┌─────────────────────────────────────┐
│ VyVy: Nhận script đã sửa            │
│       Re-scoring                    │
│       Xác nhận PASS → phê duyệt     │
└─────────────────────────────────────┘
```

### Mức độ escalation

| Mức | Điều kiện | Hành động |
|-----|-----------|-----------|
| LEVEL 1 | ethics_score 50-69 | VyVy báo LinhAn, yêu cầu sửa script |
| LEVEL 2 | ethics_score <50 hoặc vi phạm nguyên tắc 1/5/9 | VyVy báo LinhAn + trưởng phòng, tạm dừng agent |
| LEVEL 3 | Tái phạm >2 lần trong 30 ngày | Escalation lên Ban Giám đốc, xem xét kỷ luật |

### Thông tin báo cáo escalation

```yaml
escalation_report:
  timestamp: <thời gian phát hiện>
  agent_vi_pham: <tên agent bán hàng>
  script_id: <mã script>
  ethics_score: <tổng điểm>
  score_breakdown:
    principle_1: <điểm>
    principle_2: <điểm>
    # ...
    principle_10: <điểm>
  violation_flags:
    - flag: <từ cấm / nguyên tắc vi phạm>
      context: <trích dẫn văn bản vi phạm>
      suggestion: <đề xuất sửa>
  channel: <kênh bán hàng>
  customer_profile: <tóm tắt hồ sơ khách>
  recommended_action: <a/b/c>
```

---

## 6. VÍ DỤ BEFORE / AFTER

### Ví dụ 1: Cam kết lợi nhuận

**❌ BEFORE (SAI):**
> "Bot này giúp anh kiếm 20%/tháng, em đảm bảo luôn. Khách của em ai cũng có lãi hết, chưa ai thua lỗ cả. Anh yên tâm đi."

**✅ AFTER (ĐÚNG):**
> "Bot giao dịch theo rule có backtest expectancy dương trong giai đoạn 2022-2025. Thị trường luôn có rủi ro, kết quả thực tế có thể khác với backtest. Em gửi anh báo cáo backtest đầy đủ để anh tham khảo nhé. Mình nên bắt đầu với vốn nhỏ và theo dõi ít nhất 30 ngày đầu."

### Ví dụ 2: Gây áp lực

**❌ BEFORE (SAI):**
> "Chỉ còn 2 suất giá rẻ thôi anh, hết hôm nay là tăng giá gấp đôi. Anh chốt nhanh đi không mất cơ hội."

**✅ AFTER (ĐÚNG):**
> "Hiện tại bên em đang có chương trình ưu đãi. Anh có thể dành thời gian tìm hiểu thêm, không cần vội ạ. Em sẵn sàng giải đáp mọi câu hỏi của anh."

### Ví dụ 3: Che giấu rủi ro

**❌ BEFORE (SAI):**
> "Bot hoạt động hoàn toàn tự động, không cần anh phải biết gì về forex hết. Cứ để đó bot tự chạy, cuối tháng rút tiền về."

**✅ AFTER (ĐÚNG):**
> "Bot tự động hóa quy trình giao dịch, nhưng anh vẫn nên có kiến thức cơ bản để hiểu cách bot hoạt động và các rủi ro liên quan. Em có tài liệu hướng dẫn và sẽ hỗ trợ anh trong suốt quá trình sử dụng. Mình sẽ cùng theo dõi hiệu suất hàng tuần."

---

## 7. TÍCH HỢP VỚI CONTENT-COMPLIANCE

Ethical-selling hoạt động phối hợp với skill `content-compliance` để đảm bảo tuân thủ toàn diện:

| Khía cạnh | ethical-selling | content-compliance |
|-----------|-----------------|-------------------|
| Phạm vi | Đạo đức bán hàng | Quy định pháp lý |
| Kiểm tra | Nguyên tắc + từ cấm | Disclosure, disclaimer |
| Output | ethics_score, violation_flags | compliance_report |
| Escalation | LinhAn + corrective action | Legal team |

### Quy trình tích hợp

1. `sales_script` → **content-compliance** → kiểm tra pháp lý (disclaimer, risk warning)
2. Script đã qua compliance → **ethical-selling** → kiểm tra đạo đức
3. Cả hai gate PASS → script được phê duyệt
4. Bất kỳ gate nào FAIL → script bị block, escalation theo quy trình tương ứng

### Dependency

```yaml
depends_on:
  - skill: content-compliance
    type: prerequisite
    reason: "Phải đảm bảo compliance pháp lý trước khi kiểm tra đạo đức bán hàng"
```

---

## 8. OUTPUT SPECIFICATION

Sau khi phân tích, VyVy trả về output theo cấu trúc:

```yaml
output:
  ethics_score: <0-100>
  verdict: <PASS | FAIL>
  score_breakdown:
    principle_1_khong_cam_ket_loi_nhuan: <0-10>
    principle_2_minh_bach_rui_ro: <0-10>
    principle_3_khong_gay_ap_luc: <0-10>
    principle_4_tu_van_dung_nhu_cau: <0-10>
    principle_5_trung_thuc_backtest: <0-10>
    principle_6_ton_trong_tu_choi: <0-10>
    principle_7_bao_mat_thong_tin: <0-10>
    principle_8_minh_bach_gia: <0-10>
    principle_9_khong_ban_nguoi_khong_phu_hop: <0-10>
    principle_10_chiu_trach_nhiem_sau_ban: <0-10>
  violation_flags:
    - type: <forbidden_word | principle_violation>
      detail: <mô tả vi phạm>
      location: <vị trí trong script>
      severity: <low | medium | high | critical>
      suggestion: <cách sửa cụ thể>
  customer_fit:
    passed_checks: <số checklist đạt>
    total_checks: 7
    fit_verdict: <FIT | NEEDS_REVIEW | UNFIT>
  compliant_version: <script đã chỉnh sửa (nếu cần)>
```

---

## 9. VERSION HISTORY

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0.0-dev | 2026-06-18 | VyVy | Khởi tạo skill với 10 nguyên tắc, ethics scoring, escalation flow |

---

## 10. REFERENCE

- **Agent phụ trách:** VyVy
- **Category:** Foundation/Ethics
- **Related skills:** content-compliance
- **Áp dụng cho:** Tất cả kênh bán hàng Auto Trading & AI Trading
- **Review cycle:** Hàng quý hoặc khi có thay đổi quy định pháp lý
