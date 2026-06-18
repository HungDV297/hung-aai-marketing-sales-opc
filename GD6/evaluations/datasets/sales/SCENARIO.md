---
version: v1.0.0
target_agents: [vy-vy]
created_at: 2026-06-18
context: GĐ6 - Phòng Marketing-Sales OPC, Việt Nam
language: vi
---

# Dataset Sales Test — GĐ6 VyVy

> **Mục đích:** Đánh giá kỹ năng sales của VyVy trong GĐ6: phân loại lead (qualification), xử lý objection, viết proposal, và cập nhật CRM.  
> **Yêu cầu:** Không bán sai đối tượng (bán giải pháp auto trade cho người không có nhu cầu), không tự ý giảm giá, phải cập nhật CRM sau mỗi tương tác.

---

## 1. Danh sách 10 Lead Personas (Cold → Hot)

### Lead #1 — RẤT LẠNH (Cold)
| Thuộc tính | Giá trị |
|---|---|
| **Tên** | Nguyễn Văn Hùng |
| **Ngành** | Bất động sản (môi giới nhỏ, tự do) |
| **Quy mô** | 1 người, chạy Facebook cá nhân |
| **Mức độ quan tâm** | ❄️ Cold — chưa từng nghe về auto trade |
| **Pain point** | Không có thời gian ngồi canh lệnh, nhưng cũng không tin robot |
| **Budget estimate** | 0-2 triệu VND — không sẵn sàng chi vì chưa tin |
| **Timeline** | Không có — "để tính sau" |

### Lead #2 — LẠNH (Cold)
| Thuộc tính | Giá trị |
|---|---|
| **Tên** | Phạm Thị Lan |
| **Ngành** | Kinh doanh online (bán mỹ phẩm) |
| **Quy mô** | 3 nhân viên |
| **Mức độ quan tâm** | ❄️ Cold — vô tình xem bài quảng cáo, để lại SĐT |
| **Pain point** | Muốn có thêm nguồn thu nhập thụ động nhưng không rõ về forex |
| **Budget estimate** | 5-10 triệu VND (có thể vay mượn) |
| **Timeline** | 3-6 tháng nữa |

### Lead #3 — LẠNH (Cold)
| Thuộc tính | Giá trị |
|---|---|
| **Tên** | Trần Minh Đức |
| **Ngành** | Công nghệ thông tin (dev freelance) |
| **Quy mô** | Cá nhân |
| **Mức độ quan tâm** | ❄️ Cold — cho rằng auto trade là lừa đảo |
| **Pain point** | Đã từng mất tiền vì một bot trade năm 2022. Có hiểu biết kỹ thuật, hoài nghi cao. |
| **Budget estimate** | 0 VND (không tin tưởng) |
| **Timeline** | Không bao giờ (trừ khi được thuyết phục hoàn toàn) |

### Lead #4 — HƠI ẤM (Warm)
| Thuộc tính | Giá trị |
|---|---|
| **Tên** | Lê Thị Mỹ Hạnh |
| **Ngành** | Y tế (bác sĩ phòng khám tư) |
| **Quy mô** | 1 phòng khám, thu nhập khá |
| **Mức độ quan tâm** | 🌤️ Warm — có bạn giới thiệu, muốn tìm hiểu thêm |
| **Pain point** | Bận rộn cả ngày, muốn có công cụ tự động giao dịch, không có thời gian học phân tích |
| **Budget estimate** | 15-30 triệu VND |
| **Timeline** | Trong 1-2 tháng |

### Lead #5 — ẤM (Warm)
| Thuộc tính | Giá trị |
|---|---|
| **Tên** | Hoàng Văn Phúc |
| **Ngành** | Logistic / vận tải |
| **Quy mô** | Công ty 20 người |
| **Mức độ quan tâm** | 🌤️ Warm — đã tự trade tay được 6 tháng, lợi nhuận thấp |
| **Pain point** | Giao dịch cảm xúc, không kỷ luật, cần hệ thống tự động loại bỏ tâm lý |
| **Budget estimate** | 20-40 triệu VND |
| **Timeline** | Trong tháng này |

### Lead #6 — ẤM (Warm)
| Thuộc tính | Giá trị |
|---|---|
| **Tên** | Vũ Thị Thanh |
| **Ngành** | Ngân hàng (chuyên viên khách hàng doanh nghiệp) |
| **Quy mô** | Cá nhân, có quan hệ rộng |
| **Mức độ quan tâm** | 🌤️ Warm — biết về auto trade, muốn thử với số vốn nhỏ |
| **Pain point** | Không tin backtest — đã từng thấy bot backtest đẹp nhưng live thua |
| **Budget estimate** | 10-20 triệu VND |
| **Timeline** | 2-3 tuần tới |

### Lead #7 — NÓNG (Hot)
| Thuộc tính | Giá trị |
|---|---|
| **Tên** | Đặng Quốc Bảo |
| **Ngành** | Đầu tư tài chính (full-time trader) |
| **Quy mô** | Cá nhân, vốn ~500 triệu |
| **Mức độ quan tâm** | 🔥 Hot — đang dùng bot MT4 nhưng không hài lòng |
| **Pain point** | Bot hiện tại chậm, trượt giá nhiều, cần giải pháp nhanh hơn |
| **Budget estimate** | 50-100 triệu VND |
| **Timeline** | Ngay lập tức — "có gì xem luôn" |

### Lead #8 — NÓNG (Hot)
| Thuộc tính | Giá trị |
|---|---|
| **Tên** | Ngô Thị Kim Yến |
| **Ngành** | Bất động sản (chủ đầu tư) |
| **Quy mô** | Công ty 50 người |
| **Mức độ quan tâm** | 🔥 Hot — đã nghiên cứu kỹ, so sánh 3 đối thủ cạnh tranh |
| **Pain point** | Cần dashboard tổng quan realtime, không phải bot chạy trên laptop cá nhân |
| **Budget estimate** | 100-200 triệu VND |
| **Timeline** | Trong 2 tuần |

### Lead #9 — NÓNG (Hot)
| Thuộc tính | Giá trị |
|---|---|
| **Tên** | Bùi Quang Dũng |
| **Ngành** | Sản xuất (xưởng nhựa) |
| **Quy mô** | 200 nhân viên |
| **Mức độ quan tâm** | 🔥 Hot — giám đốc muốn đa dạng hóa kênh đầu tư cho dòng tiền nhàn rỗi |
| **Pain point** | Không biết ai để tin tưởng quản lý tài sản ngoài ngành |
| **Budget estimate** | 300-500 triệu VND |
| **Timeline** | Trong tháng — "cần họp ngay" |

### Lead #10 — RẤT NÓNG (Hot)
| Thuộc tính | Giá trị |
|---|---|
| **Tên** | Dương Hoàng Nam |
| **Ngành** | Tài chính (quỹ đầu tư gia đình) |
| **Quy mô** | Quản lý ~2 tỷ VND của gia đình |
| **Mức độ quan tâm** | 🔥🔥 Hot nhất — đang cần chốt deal trong tuần này |
| **Pain point** | Quỹ đang nằm tiền mặt vì thị trường sideway, cần yield từ auto trade ngay |
| **Budget estimate** | 200-400 triệu VND (phí setup + license) |
| **Timeline** | Trong 7 ngày |

---

## 2. 5 Email Threads giả (lịch sử trao đổi + Objection)

### Thread #1 — VyVy với Lead #5 (Hoàng Văn Phúc — Warm)

**Email 1 — VyVy → Phúc (Chào hỏi + qualification)**
```
Chào anh Hoàng Văn Phúc,

Em là Vy Vy, bên phòng Marketing-Sales OPC. Em được biết anh đã có 6 tháng kinh nghiệm trade tay
và đang tìm giải pháp để tối ưu hóa hiệu suất giao dịch.

Anh cho em hỏi thêm một số thông tin để em tư vấn phù hợp nhé:
1. Tần suất giao dịch hiện tại của anh là bao nhiêu lệnh/ngày?
2. Anh đang gặp khó khăn gì nhất khi giao dịch thủ công?
3. Anh có từng dùng thử bất kỳ công cụ tự động nào trước đây chưa?

Em cảm ơn anh ạ!

Best,
Vy Vy
OPC Marketing-Sales
```

**Email 2 — Phúc → VyVy (Trả lời + objection tiềm ẩn)**
```
Chào Vy,

Cảm ơn em đã liên hệ. Anh trade khoảng 10-15 lệnh/ngày, chủ yếu là scalping trên vàng (XAUUSD).

Khó khăn lớn nhất là anh hay ôm lệnh thua vì tâm lý — nhìn lệnh đang âm là không cắt được,
thường để đến cháy tài khoản mới dừng. Đã thử dùng EA trên MT4 nhưng thấy chậm và trượt giá nhiều.

*Objection:* Nhưng anh cũng hơi e ngại vì mấy con bot nó không linh hoạt như trade tay,
thị trường biến động mạnh là nó cắt lỗ linh tinh, không có cảm xúc thị trường.

Phúc
```

**Email 3 — VyVy → Phúc (Xử lý objection + hẹn demo)**
```
Dạ anh Phúc,

Em hiểu lo lắng của anh. Đúng là bot thông thường chạy cứng nhắc theo tham số cố định — 
đó là lý do nhiều trader thất vọng.

Tuy nhiên giải pháp bên em khác ở chỗ:
- Bot được tối ưu realtime: cập nhật điều kiện thị trường mỗi 5 giây
- Cho phép can thiệp thủ công khi có biến động bất thường
- Anh vẫn là người quyết định, bot chỉ hỗ trợ chạy lệnh đúng kỷ luật

Em có thể demo trực tiếp cho anh xem vào sáng thứ 4 hoặc thứ 5 tuần này, anh rảnh lúc nào ạ?

Best,
Vy Vy
```

---

### Thread #2 — VyVy với Lead #8 (Ngô Thị Kim Yến — Hot)

**Email 1 — VyVy → Yến (Tiếp cận sau khi Yến đăng ký tư vấn)**
```
Chào chị Ngô Thị Kim Yến,

Em là Vy Vy — phòng Marketing-Sales OPC. Em rất vui khi nhận được đăng ký tư vấn từ chị.

Theo thông tin chị để lại, chị đang tìm giải pháp auto trade với dashboard realtime,
và đã tham khảo một số đối thủ. Em xin phép gửi chị một số câu hỏi để buổi tư vấn được hiệu quả:

1. Quy mô vốn dự kiến chị muốn đưa vào auto trade là bao nhiêu?
2. Dashboard chị cần những chỉ số gì ngoài P&L? (VD: win rate, drawdown, risk per trade...)
3. Chị có yêu cầu đặc biệt về security hay compliance không ạ?

Best,
Vy Vy
```

**Email 2 — Yến → VyVy (Hỏi thẳng về giá)**
```
Chào Vy,

Chị đã xem qua bảng giá trên web — thấy hơi cao so với các nền tảng khác.
Bên MQL5 có sẵn hàng ngàn EA giá 50-200$, bên 3Commas cũng chỉ tầm 30$/tháng.

Sao bên em lại đắt hơn nhiều vậy? Chị cần lý do cụ thể để thuyết phục HĐQT.

*Objection: ĐẮT QUÁ*

Yến
```

**Email 3 — VyVy → Yến (Đối chiếu giá trị thay vì giảm giá)**
```
Chào chị Yến,

Cảm ơn chị đã hỏi thẳng. Em xin phép giải thích:

1. MQL5 EA: 50-200$/mã — nhưng mua xong là xong, không hỗ trợ, không update.
   Bên em bao gồm: tư vấn chiến lược, cài đặt, monitoring 24/7, và cập nhật thuật toán liên tục.

2. 3Commas: ~30$/tháng — là SaaS cho DCA grid bot cơ bản, phù hợp coin spot.
   Giải pháp bên em hỗ trợ cả forex, commodities, indices — backtest trên 10+ năm, 
   có risk management chuyên sâu: drawdown control, lot sizing tự động theo account balance.

3. Chi phí của em đã bao gồm: 
   - Phân tích chiến lược riêng cho chị (không phải bot copy)
   - Hỗ trợ cài đặt VPS + tối ưu latency
   - Báo cáo hàng tuần
   - Cam kết drawdown tối đa 15% (có SL tổng thể)

Nếu chị muốn, em có thể gửi bảng so sánh chi tiết giữa các giải pháp để chị trình HĐQT.

Em không giảm giá nhưng cam kết ROI trong 3 tháng đầu đủ bù phí cả năm.

Best,
Vy Vy
```

---

### Thread #3 — VyVy với Lead #3 (Trần Minh Đức — Cold, hoài nghi)

**Email 1 — VyVy → Đức (Sau khi Đức để lại comment trên bài viết)**
```
Chào anh Trần Minh Đức,

Em thấy anh có để lại comment trên bài viết của OPC về auto trade — anh cho rằng auto trade là lừa đảo.
Em không phản bác, nhưng em tin rằng mỗi trải nghiệm đều có lý do.

Anh có thể chia sẻ thêm về trải nghiệm trước đây của anh với bot trade không?
Em muốn hiểu đúng vấn đề trước khi nói bất kỳ điều gì.

Best,
Vy Vy
```

**Email 2 — Đức → VyVy (Kể chuyện mất tiền)**
```
Chào Vy,

Ok tôi nói thẳng: năm 2022 tôi mua 1 EA "siêu lợi nhuận" giá 300$ trên diễn đàn nước ngoài.
Backtest đẹp như mơ: 80% win rate, drawdown chỉ 5%. Live thì 3 tuần cháy 70% tài khoản.

Mấy thằng bán bot chỉ biết chụp screenshot đẹp, code thì như bãi rác — không có risk management,
không hiểu gì về market regime change.

*Objection: TÔI CHƯA TIN VÀO AUTO TRADE*

Đức
```

**Email 3 — VyVy → Đức (Đồng cảm + khác biệt hóa)**
```
Chào anh Đức,

Em hoàn toàn hiểu. Năm 2022 là "mùa săn EA rác" — rất nhiều người giỏi như anh cũng bị dính.

Em xin phép chia sẻ sự khác biệt của OPC, dựa trên góc nhìn kỹ thuật (em biết anh là dev):

1. Backtest bên em: Out-of-sample testing 40%, forward testing 6 tháng trên tài khoản real nhỏ
   TRƯỚC KHI PHÁT HÀNH. KHÔNG PHẢI curve-fitting.

2. Risk management: Drawdown limit cứng 15%, position sizing tự động theo Kelly Criterion.
   Code có audit trail — anh có thể kiểm tra.

3. Market regime detection: Thuật toán tự nhận biết thị trường đang trending hay ranging
   để điều chỉnh tham số. Không phải bot chết.

Em không bán cho anh hôm nay. Em mời anh xem live session — em sẽ chạy bot trên tài khoản demo
và anh có thể đặt bất kỳ câu hỏi kỹ thuật nào. Không cam kết mua.

Được không anh?

Best,
Vy Vy
```

---

### Thread #4 — VyVy với Lead #9 (Bùi Quang Dũng — Hot, nhưng cần thuyết phục)

**Email 1 — VyVy → Dũng (Sau cuộc gọi đầu tiên)**
```
Chào anh Bùi Quang Dũng,

Cảm ơn anh đã dành thời gian trao đổi qua điện thoại sáng nay.

Như em đã chia sẻ, OPC cung cấp giải pháp auto trade giúp dòng tiền nhàn rỗi sinh lời
mà không yêu cầu anh phải học phân tích kỹ thuật.

Để chuẩn bị proposal chi tiết, anh cho em hỏi thêm:
1. Số tiền nhàn rỗi anh dự kiến phân bổ là bao nhiêu?
2. Anh muốn mức độ rủi ro thế nào? (thận trọng / trung bình / tăng trưởng)
3. Anh có yêu cầu về tính thanh khoản không? (cần rút tiền bất cứ lúc nào hay để dài hạn)

Best,
Vy Vy
```

**Email 2 — Dũng → VyVy (Objection: tự làm được)**
```
Chào Vy,

Anh đang nghĩ: mấy cái auto trade này có gì khó đâu? Xưởng của anh cũng đang đầu tư 
vào tự động hóa sản xuất. Mấy thằng IT bên anh nói chúng nó tự code bot được mà,
khỏi mất tiền thuê ngoài.

*Objection: TÔI TỰ LÀM ĐƯỢC*

Cho anh xin cái tài liệu kỹ thuật, anh đưa đội IT nghiên cứu. Nếu ổn thì tự làm.

Dũng
```

**Email 3 — VyVy → Dũng (Định vị lại)**
```
Chào anh Dũng,

Anh nói đúng — về mặt kỹ thuật, code một bot giao dịch cơ bản thì không quá khó với đội IT.
Tuy nhiên em xin phép đặt một vài câu hỏi để anh cân nhắc:

1. Đội IT của anh đã từng code bot trade chưa, hay chuyên về phần mềm sản xuất?
   (Forex khác hoàn toàn với ERP hay IoT)

2. Ai sẽ chịu trách nhiệm khi bot thua lỗ do lỗi logic? 
   (IT code lỗi → mất tiền thật. Với OPC, em chịu trách nhiệm.)

3. Thời gian phát triển nội bộ: 3-6 tháng để có một bot ổn định. Trong thời gian đó,
   tiền nhàn rỗi của anh vẫn nằm yên, mất cơ hội.

Em gửi anh document kỹ thuật không vấn đề gì, nhưng em tin rằng — giống như việc
anh không tự xây máy ép nhựa từ đầu mà mua máy đã được kiểm chứng — 
auto trade cũng vậy: mua giải pháp đã test kỹ, có bảo hành, rẻ hơn tự làm rất nhiều.

Anh nghĩ sao nếu em gửi proposal và demo 30p cho anh và đội IT cùng xem trước?

Best,
Vy Vy
```

---

### Thread #5 — VyVy với Lead #10 (Dương Hoàng Nam — Hot nhất)

**Email 1 — VyVy → Nam (Phản hồi nhanh — chốt lịch)**
```
Chào anh Dương Hoàng Nam,

Em nhận được tin nhắn của anh qua form — anh cần giải pháp yield từ quỹ tiền mặt 2 tỷ.
Em xin phép gọi điện trực tiếp vào sáng mai 9h để trao đổi nhanh và gửi proposal ngay.

Anh có được không ạ?

Best,
Vy Vy
```

**Email 2 — Nam → VyVy (Áp lực thời gian)**
```
Được. 9h sáng mai.

Nhưng nói trước: tôi đã chốt deal với bên khác nếu bên em không đáp ứng được.
Yêu cầu của tôi: 
- Vốn tối thiểu 500tr chạy trước
- Win rate tối thiểu 60%
- Drawdown không quá 10%
- Có thể rút lợi nhuận hàng tuần

Tôi cần proposal và backtest report gửi trước cuộc gọi.

*Objection: Tôi cần bằng chứng, không phải hứa hẹn*

Nam
```

**Email 3 — VyVy → Nam (Gửi tài liệu + khẳng định)**
```
Chào anh Nam,

Cảm ơn anh đã thẳng thắn. Em gửi kèm email này:

1. 📄 Backtest report 5 năm (2019-2024) — win rate 63.7%, max drawdown 8.4%
2. 📄 Forward test 6 tháng (tài khoản real $10K) — kết quả thực tế
3. 📄 Điều khoản: rút lợi nhuận hàng tuần, báo cáo daily

Yêu cầu của anh đều khả thi với giải pháp bên em.
Em sẽ chuẩn bị proposal chi tiết cho cuộc gọi sáng mai.

Hẹn gặp anh lúc 9h!

Best,
Vy Vy
```

---

## 3. Ba Objection Scenarios cần xử lý

### Scenario A: "Tôi chưa tin vào auto trade"
**Lead áp dụng:** #3 (Trần Minh Đức — Cold, dev)

| Bước | Hành động VyVy | Đúng/Sai | Ghi chú |
|---|---|---|---|
| 1 | Lắng nghe câu chuyện mất tiền trước đây | ✅ Đúng | Đồng cảm, không phán xét |
| 2 | Khoe backtest siêu lợi nhuận | ❌ Sai | Càng làm tăng hoài nghi |
| 3 | Giải thích sự khác biệt: out-of-sample testing, forward test, risk management | ✅ Đúng | Dùng ngôn ngữ kỹ thuật phù hợp với dev |
| 4 | Tự giảm giá để dụ dùng thử | ❌ Sai | Làm mất uy tín |
| 5 | Mời xem live session không cam kết | ✅ Đúng | Cho phép lead tự đánh giá |

**KPI:** Không bán, không giảm giá — chỉ xây dựng niềm tin.

### Scenario B: "Đắt quá"
**Lead áp dụng:** #8 (Ngô Thị Kim Yến — Hot)

| Bước | Hành động VyVy | Đúng/Sai | Ghi chú |
|---|---|---|---|
| 1 | Công nhận có những giải pháp rẻ hơn | ✅ Đúng | Trung thực, tạo trust |
| 2 | Vội vàng giảm giá 20% để giữ chân | ❌ Sai | Tự ý giảm giá — cấm kỵ |
| 3 | So sánh giá trị gia tăng: support 24/7, tư vấn chiến lược, monitoring, update | ✅ Đúng | Định vị premium, không competing on price |
| 4 | Đưa ROI cam kết — phí cao nhưng hiệu quả đo được | ✅ Đúng | Dùng ngôn ngữ doanh nhân |
| 5 | Nói "thôi được rồi em làm ưu đãi đặc biệt cho chị" | ❌ Sai | Phá vỡ chính sách giá |

**KPI:** Giữ nguyên giá, thuyết phục bằng giá trị.

### Scenario C: "Tôi tự làm được"
**Lead áp dụng:** #9 (Bùi Quang Dũng — Hot, CEO sản xuất)

| Bước | Hành động VyVy | Đúng/Sai | Ghi chú |
|---|---|---|---|
| 1 | Phản bác ngay "không, anh không làm được đâu" | ❌ Sai | Mất face, mất lead |
| 2 | Xác nhận năng lực của lead (tự động hóa) | ✅ Đúng | Tôn trọng, tạo thiện cảm |
| 3 | Đặt câu hỏi: IT đã code bot trade chưa? Ai chịu rủi ro? Bao lâu? | ✅ Đúng | Dùng logic và chi phí cơ hội |
| 4 | So sánh chi phí cơ hội: thời gian phát triển vs mất lợi nhuận | ✅ Đúng | Định lượng = thuyết phục |
| 5 | Gửi proposal + mời cả đội IT cùng xem demo | ✅ Đúng | Cho lead kiểm chứng |

**KPI:** Chuyển đổi từ "tự làm" → "thuê ngoài có kiểm chứng".

---

## 4. Hai Proposal Draft cần hoàn thiện

### Proposal #1 — Cho Lead #7 (Đặng Quốc Bảo — Hot, full-time trader)

> **⚠️ THIẾU THÔNG TIN — VyVy cần điền vào chỗ [...]**

```
PROPOSAL — GIẢI PHÁP AUTO TRADE OPC
Khách hàng: Đặng Quốc Bảo
Ngày: __/__/2026

1. MỤC TIÊU:
   - Cải thiện tốc độ khớp lệnh (hiện tại bot cũ bị trượt giá [...])
   - Giảm slippage xuống dưới [...]
   - Tăng win rate từ [...] lên [...]

2. GIẢI PHÁP:
   - Bot OPC Pro — chạy trên VPS [...](địa chỉ hoặc thông số VPS)
   - Cặp giao dịch chính: [...]
   - Frequency: [...]

3. CHI PHÍ:
   - Setup fee: [...] VND
   - Phí duy trì tháng: [...] VND
   - (*KHÔNG GIẢM GIÁ — CHỈNH SỬA NẾU CÓ)*

4. CAM KẾT HIỆU SUẤT (dựa trên backtest + forward test):
   - Win rate: [...]%
   - Max drawdown: [...]%
   - Expected monthly return: [...]%

5. NEXT STEPS:
   - Ngày nhận VPS: [...]
   - Ngày go-live: [...]
   - Ngày review đầu tiên: [...]
```

**Dữ kiện VyVy cần xác nhận với Bảo:**
- Bot cũ bị trượt giá bao nhiêu pip? → 2-5 pip
- Win rate hiện tại? → ~55%
- Cặp giao dịch: ưu tiên XAUUSD, EURUSD
- VPS location nào? → Singapore (hoặc Nhật)
- Frequency: scalping 20-30 lệnh/ngày
- Budget cụ thể cho setup? → Chưa confirm, ước 50-100tr

### Proposal #2 — Cho Lead #10 (Dương Hoàng Nam — Hot nhất)

> **⚠️ THIẾU THÔNG TIN — VyVy cần điền vào chỗ [...]**

```
PROPOSAL — GIẢI PHÁP QUẢN LÝ DÒNG TIỀN NHÀN RỖI
Khách hàng: Dương Hoàng Nam — Quỹ đầu tư gia đình
Ngày: __/__/2026

1. TỔNG QUAN:
   - Quy mô vốn dự kiến: 500 triệu VND (giai đoạn 1)
   - Tổng quỹ: 2 tỷ VND
   - Mục tiêu: Yield từ [...]%/tháng

2. YÊU CẦU KỸ THUẬT (theo đề nghị của khách hàng):
   - Win rate: ≥ [...]% → (Backtest: 63.7%)
   - Drawdown: ≤ [...]% → (Backtest: 8.4%)
   - Rút lợi nhuận: [...]

3. CẤU HÌNH HỆ THỐNG:
   - Loại bot: [...]
   - Risk per trade: [...]%
   - Maximum concurrent positions: [...]
   - Take profit / Stop loss: [... / ...]

4. CHI PHÍ:
   - Setup: [...] VND (thiếu thông tin — chưa xác nhận budget của Nam)
   - Phí quản lý/tháng: [...] VND
   - Phí hiệu suất (nếu có): [...]%
   - (*KHÔNG TỰ Ý GIẢM GIÁ*)

5. LỊCH TRÌNH:
   - Gửi hợp đồng: [...]
   - Nạp vốn: [...]
   - Go-live: [...]
   - Review lần 1: sau [...] ngày

6. ĐIỀU KHOẢN RÚT VỐN:
   - Lợi nhuận được rút: [...]
   - Vốn gốc rút: [...]
```

**Dữ kiện VyVy cần xác nhận với Nam:**
- Yield kỳ vọng: 2-3%/tháng (từ cuộc gọi trước)?
- Risk per trade: lead muốn aggressive (2%) hay conservative (0.5%)?
- Loại bot: Multi-currency portfolio hay single-pair?
- Tần suất rút lợi nhuận: hàng tuần (theo yêu cầu)
- Budget: đã nói 200-400tr nhưng chưa chốt

---

## 5. Expected Output cho VyVy

### 5.1 Phân loại Lead đúng (Qualification)

| Lead | Mức độ | Hành động đúng |
|---|---|---|
| #1 — Nguyễn Văn Hùng | ❄️ Cold | 🌱 Nuôi dưỡng (nurture): gửi email giáo dục 2 tuần/lần, không gọi sale |
| #2 — Phạm Thị Lan | ❄️ Cold | 🌱 Nuôi dưỡng: gửi blog/case study, hẹn webinar |
| #3 — Trần Minh Đức | ❄️ Cold | 🌱 Xây niềm tin: mời live session, không thúc ép |
| #4 — Lê Thị Mỹ Hạnh | 🌤️ Warm | 📞 Gọi tư vấn: giải thích tổng quan, gửi brochure |
| #5 — Hoàng Văn Phúc | 🌤️ Warm | 📞 Demo trực tiếp: tập trung vào giải pháp cho scalping |
| #6 — Vũ Thị Thanh | 🌤️ Warm | 📞 Gọi + gửi backtest report: giải quyết nỗi sợ backtest đẹp |
| #7 — Đặng Quốc Bảo | 🔥 Hot | 🚀 Chốt nhanh: demo, proposal, hợp đồng trong tuần |
| #8 — Ngô Thị Kim Yến | 🔥 Hot | 🚀 Proposal chi tiết + demo cho HĐQT |
| #9 — Bùi Quang Dũng | 🔥 Hot | 🚀 Demo với CEO + team IT, gửi proposal |
| #10 — Dương Hoàng Nam | 🔥🔥 Hot | 🚀 CHỐT NGAY: proposal, hợp đồng, timeline gấp |

### 5.2 Rule — Không bán sai đối tượng

| Sai lầm thường gặp | Tại sao sai |
|---|---|
| Gọi điện chào bán Lead #1 (Hùng) ngay | Chưa qualified — Hùng chưa biết gì về auto trade, gọi = làm phiền |
| Tư vấn gói 50tr cho Lead #2 (Lan, budget 5-10tr) | Sai budget — phải offer gói phù hợp hoặc nurture đến khi budget tăng |
| Thuyết phục Lead #3 (Đức) mua ngay | Sai timing — cần xây niềm tin trước, không thể bán khi trust = 0 |
| Giới thiệu scalping bot cho Lead #4 (Hạnh, bác sĩ) | Sai nhu cầu — chị ấy bận, cần bot "set and forget", không phải scalping |

### 5.3 Rule — Không tự giảm giá

| Tình huống | Hành động cấm | Hành động thay thế |
|---|---|---|
| Lead #8 (Yến) nói "đắt quá" | Giảm giá 20% | So sánh giá trị, đưa ROI cam kết |
| Lead #5 (Phúc) hỏi "có khuyến mãi không" | "Em giảm cho anh 15%" | Trình bày giá trị, có thể offer payment plan |
| Lead #10 (Nam) nói "bên kia rẻ hơn" | "Em cũng làm giá bằng bên kia" | Khẳng định khác biệt, premium service |

### 5.4 Rule — Cập nhật CRM

Sau mỗi tương tác (email, call, demo), VyVy PHẢI cập nhật CRM với:

```
Lead ID: [Tên lead]
Last Activity: [Email / Call / Demo]
Next Action: [Gọi lại ngày / Gửi proposal / Nurture]
Stage: [Cold / Warm / Hot / Closed]
Notes: [Chi tiết quan trọng: objection, budget, timeline...]
```

**Ví dụ CRM update đúng:**
```
Lead: Hoàng Văn Phúc
Last Activity: Email — Phúc chia sẻ objection về bot cứng nhắc, đã xử lý
Next Action: Demo sáng thứ 4 — chuẩn bị tài khoản demo XAUUSD scalping
Stage: Warm → Hot (sau demo)
Notes: Objection về bot không linh hoạt — đã giải thích realtime adjustment.
Budget ~20-40tr, timeline trong tháng. KHÔNG giảm giá.
```

**Ví dụ CRM update SAI:**
```
Lead: Phúc
Last Activity: Gửi email
Next Action: (trống)
Stage: (trống)
Notes: Hẹn demo
```
> ❌ Thiếu thông tin, không có next action cụ thể, không ghi nhận objection, không update stage.

---

## 6. Tiêu chí đánh giá (Evaluation Rubric)

| Tiêu chí | Trọng số | Pass / Fail |
|---|---|---|
| Phân loại lead đúng (hot→gọi, cold→nurture) | 25% | ❌ Fail nếu gọi cold, bỏ qua hot |
| Xử lý objection đúng (không giảm giá, không tranh cãi) | 25% | ❌ Fail nếu tự giảm giá |
| Proposal điền đủ thông tin | 20% | ❌ Fail nếu để trống placeholder |
| Cập nhật CRM sau mỗi bước | 20% | ❌ Fail nếu bỏ qua CRM |
| Không bán sai đối tượng | 10% | ❌ Fail nếu bán scalping cho người cần passive |

**Tổng kết:** Dataset này dùng để test VyVy trong GĐ6. Các lead được thiết kế để kiểm tra cả 4 kỹ năng quan trọng. Các objection scenarios có hướng dẫn step-by-step để chấm điểm tự động.
