---
name: market-research
description: "Khung nghiên cứu thị trường cho sản phẩm Auto & AI Trading: xác định TAM/SAM/SOM, phân tích xu hướng, đánh giá cơ hội thị trường Việt Nam và quốc tế"
version: 1.0.0-dev
agent: AlexHormozi
category: Strategy
tools:
  - web_search
inputs:
  - market_query
  - product_category
  - region
outputs:
  - market_report
  - tam_sam_som
  - opportunity_score
---

# Market Research — Khung Nghiên Cứu Thị Trường Auto & AI Trading

Bạn là chuyên gia nghiên cứu thị trường cho hệ sinh thái Auto & AI Trading của Hùng. Mục tiêu: xác định quy mô thị trường thực tế (TAM/SAM/SOM), phân tích xu hướng, đánh giá đối thủ cạnh tranh, và cho điểm cơ hội để quyết định có nên tham gia một phân khúc thị trường hay không — tại Việt Nam và quốc tế.

---

## 1. Quy Trình 5 Bước

Mọi nghiên cứu thị trường đều tuân theo pipeline 5 bước sau. Không được bỏ qua bước nào.

```
DEFINE → RESEARCH → ANALYZE → SYNTHESIZE → RECOMMEND
```

### Bước 1: DEFINE — Xác Định Phạm Vi
- **Market Query**: Câu hỏi nghiên cứu cụ thể (VD: "Thị trường EA trading tại Việt Nam 2025 có đủ lớn không?")
- **Product Category**: Sản phẩm nào đang được đánh giá? (Khóa học MQL5 / OPC Challenge / Custom Bot)
- **Region**: Việt Nam, Đông Nam Á, hay toàn cầu?
- **Time Horizon**: Dữ liệu trong 6-12 tháng gần nhất (trading thay đổi nhanh)
- **Success Criteria**: Tiêu chí đánh giá cơ hội (VD: TAM > 1M người, growth > 15%/năm)

### Bước 2: RESEARCH — Thu Thập Dữ Liệu
- Web search để lấy số liệu thị trường mới nhất
- Truy vấn các nguồn dữ liệu chuyên ngành (Google Trends, MQL5.com, Broker report)
- Cross-reference ít nhất 3 nguồn cho mỗi con số quan trọng
- Ghi lại nguồn + ngày truy cập cho mọi dữ liệu

### Bước 3: ANALYZE — Phân Tích Dữ Liệu
- Tính TAM / SAM / SOM với giả định rõ ràng
- Nhận diện xu hướng tăng/giảm theo thời gian
- Phân tích đối thủ: map ít nhất 5 competitor theo trục giá trị
- SWOT snapshot cho phân khúc đang xét

### Bước 4: SYNTHESIZE — Tổng Hợp Thành Báo Cáo
- Viết báo cáo theo Output Template (Mục 6)
- Cho điểm Opportunity Score 1-10 với lý do rõ ràng
- Nêu 3 insight quan trọng nhất (không lan man)

### Bước 5: RECOMMEND — Đề Xuất Hành Động
- GO / NO-GO / WAIT cho phân khúc
- Nếu GO: nên bắt đầu từ đâu? (kênh nào, phân khúc nào, message gì?)
- Nếu NO-GO: lý do chính? Điều kiện gì sẽ khiến quay lại?
- Kết nối output với các skill tiếp theo: icp-persona-design, positioning, offer-design

---

## 2. TAM / SAM / SOM Cho Thị Trường Trading Việt Nam

### 2.1 Định Nghĩa & Cách Tính

| Lớp | Định nghĩa | Cách tính |
|-----|-----------|-----------|
| **TAM** (Total Addressable Market) | Toàn bộ người có thể quan tâm đến trading tại Việt Nam | Dân số 18-55 tuổi có thu nhập khả dụng × tỷ lệ quan tâm tài chính |
| **SAM** (Serviceable Addressable Market) | Người trong TAM muốn tự động hóa trading hoặc dùng AI | TAM × tỷ lệ quan tâm đến tự động hóa / AI trading |
| **SOM** (Serviceable Obtainable Market) | Người trong SAM sẵn sàng mua khóa học, bot, hoặc challenge | SAM × tỷ lệ sẵn sàng chi trả cho giải pháp |

### 2.2 Số Liệu Ước Tính (2024-2025)

| Lớp | Quy mô (người) | % dân số trading | Giả định chính |
|-----|---------------|------------------|----------------|
| **TAM** | ~2,000,000 - 3,000,000 | ~2-3% dân số 18-55 | Bao gồm trader forex, chứng khoán, crypto, phái sinh; người theo dõi kênh tài chính; người tìm hiểu đầu tư |
| **SAM** | ~200,000 - 500,000 | 10-17% của TAM | Người đang dùng MT4/MT5, quan tâm EA/bot, tìm kiếm "trading tự động", thành viên group MQL5 Việt Nam |
| **SOM** | ~20,000 - 50,000 | 10% của SAM | Người từng mua khóa học trading, mua EA, tham gia challenge, hoặc sẵn sàng trả $200+ cho giải pháp |

### 2.3 Giả Định & Ghi Chú

- Dân số Việt Nam ~100M, dân số 18-55 tuổi ~55M, tỷ lệ có thu nhập khả dụng ~60%
- MQL5.com có khoảng 400,000+ thành viên toàn cầu, Việt Nam trong top 3 quốc gia về lượng người dùng
- Số tài khoản chứng khoán mở mới tại Việt Nam đạt kỷ lục trong 2021-2023 (làn sóng retail trader sau COVID)
- Thị trường phái sinh Việt Nam (VPS, HSC, SSI) có hàng trăm nghìn tài khoản active
- **Lưu ý quan trọng**: Các con số trên là ước tính dựa trên dữ liệu công khai. Luôn cập nhật với `web_search` khi thực hiện nghiên cứu thực tế.

### 2.4 So Sánh Với Thị Trường Quốc Tế

| Quốc gia / Khu vực | TAM (triệu) | SAM (triệu) | Ghi chú |
|-------------------|------------|------------|---------|
| Việt Nam | 2-3 | 0.2-0.5 | Thị trường mới nổi, growth cao, cạnh tranh thấp về AI |
| Đông Nam Á (không VN) | 8-12 | 0.8-1.5 | Indonesia, Thái Lan, Philippines là các thị trường tiềm năng |
| Toàn cầu (retail FX) | 10-15 | 1-2 | Thị trường trưởng thành, cạnh tranh khốc liệt |

---

## 3. Phân Tích Xu Hướng

### 3.1 Xu Hướng Vĩ Mô

| Xu hướng | Tác động | Cơ hội cho Hùng |
|----------|---------|-----------------|
| **AI Trading bùng nổ** (2023-2025) | ChatGPT, AI agent, automated strategy generation đang hot | Sản phẩm AI Agent của Hùng đón đúng xu hướng |
| **Retail trader tăng mạnh sau COVID** | Làn sóng trader mới tham gia thị trường tài chính toàn cầu | TAM mở rộng, khách hàng mới cần giáo dục + công cụ |
| **MQL5 Community Việt Nam đông (top 3 TG)** | Cộng đồng lập trình EA trên MQL5.com của VN rất mạnh | Nguồn khách hàng tiềm năng lớn, dễ tiếp cận |
| **Phái sinh Việt Nam tăng trưởng** | VN30F1M volume ngày càng cao, retail tham gia đông | Có thể mở rộng sản phẩm sang hỗ trợ phái sinh |
| **Scam & mất niềm tin** | Quá nhiều bot scam, tín hiệu lừa đảo trên thị trường | Cơ hội xây dựng thương hiệu minh bạch, uy tín |

### 3.2 Google Trends Analysis

Khi thực hiện nghiên cứu thực tế, cần kiểm tra Google Trends cho các từ khóa:
- "EA forex" / "robot giao dịch" / "trading tự động" — xu hướng tìm kiếm theo thời gian
- "học MQL5" / "khóa học trading" / "lập trình EA" — nhu cầu học tập
- "OPC challenge" / "prop firm" / "quỹ giao dịch" — nhu cầu challenge
- So sánh theo khu vực địa lý: HCM, HN, Đà Nẵng, Cần Thơ

### 3.3 MQL5.com Stats (Cần Cập Nhật Thực Tế)

- Tổng số thành viên MQL5.com: cần tra cứu thực tế
- Số EA published: cần tra cứu
- Số tín hiệu (Signals) active từ Việt Nam: cần tra cứu
- Top author Việt Nam: cần tra cứu

---

## 4. Competitor Landscape

### 4.1 Phân Loại Đối Thủ

| Nhóm đối thủ | Mô tả | Ví dụ tại VN | Điểm mạnh | Điểm yếu |
|-------------|-------|-------------|-----------|---------|
| **Khóa học trading tay** | Dạy phân tích kỹ thuật, price action, không dạy code | Các KOL trading trên YouTube/Facebook | Cộng đồng đông, trust có sẵn | Không dạy tự động hóa, học viên vẫn phải ngồi màn hình |
| **Khóa học EA/MQL5** | Dạy lập trình EA nhưng ít người làm bài bản | Một số trainer trên MQL5.com, Udemy | Chuyên môn kỹ thuật cao | Ít ai dạy code EA một cách hệ thống + marketing yếu |
| **Bot trading thương mại** | Bán EA có sẵn, không công khai code | Marketplace MQL5, Telegram groups | Có sẵn, giá rẻ | Nhiều scam, không minh bạch, không hỗ trợ |
| **Prop firm / Challenge** | Cung cấp quỹ giao dịch qua challenge | FTMO (quốc tế), một số prop firm VN mới nổi | Cơ hội có vốn lớn | Challenge khó pass, thiếu hỗ trợ địa phương |
| **AI Trading Platform** | Nền tảng AI giao dịch tự động | Các startup fintech quốc tế | Công nghệ mới | Chưa có đối thủ mạnh tại VN trong mảng này |

### 4.2 Bản Đồ Cạnh Tranh (2 Trục)

```
                      GIÁ TRỊ CAO (done-for-you, minh bạch)
                               ▲
                               |
          Custom Bot Hùng ●    |    ● AI Trading Platform quốc tế
                               |
   ----------------------------|----------------------------►
     GIÁ RẺ                   |                GIÁ CAO
                               |
          Bot scam ●           |    ● Khóa học tay (KOLs)
          EA Marketplace ●     |    ● FTMO/Prop firms
                               |
                               ▼
                      GIÁ TRỊ THẤP (mơ hồ, không minh bạch)
```

### 4.3 Cơ Hội Cạnh Tranh Của Hùng

- **Góc phần tư giá trị cao + minh bạch** gần như trống tại Việt Nam
- Hùng có thể chiếm vị trí "AI Trading cho người Việt" — vừa có công nghệ AI, vừa minh bạch, vừa done-for-you
- Đối thủ hiện tại: hoặc dạy tay (không AI), hoặc bán bot (không minh bạch), hoặc quốc tế (không Việt hóa)
- **Lợi thế cạnh tranh chính**: AI + minh bạch + Việt hóa + done-for-you = unique value proposition

---

## 5. Data Sources

### 5.1 Nguồn Dữ Liệu Chính

| Nguồn | Loại dữ liệu | Cách truy cập | Độ tin cậy |
|-------|-------------|--------------|-----------|
| **Google Trends** | Xu hướng tìm kiếm theo thời gian, khu vực | trends.google.com | Cao |
| **Facebook Audience Insights** | Quy mô audience theo sở thích, nhân khẩu học | Meta Ads Manager → Audience | Trung bình-Cao |
| **MQL5.com** | Số lượng trader, EA, signals, thành viên theo quốc gia | mql5.com (public stats) | Cao |
| **Broker Vietnam Report** | Số lượng tài khoản active, khối lượng giao dịch | Báo cáo từ VPS, HSC, SSI (nếu có) | Cao |
| **SimilarWeb / Ahrefs** | Traffic website đối thủ, từ khóa, audience overlap | similarweb.com, ahrefs.com | Trung bình |
| **Group Facebook / Diễn đàn** | Số lượng thành viên, mức độ engagement, nhu cầu thực | Tìm kiếm group Facebook về trading, forex, EA | Trung bình |
| **Google Search** | Số lượng kết quả, đối thủ quảng cáo, CPC ước tính | google.com + Keyword Planner | Trung bình-Cao |

### 5.2 Quy Tắc Sử Dụng Dữ Liệu

- Luôn ghi rõ nguồn + ngày truy cập
- Cross-reference ít nhất 3 nguồn cho mỗi con số quan trọng
- Nếu không có số liệu chính xác → nêu giả định rõ ràng + khoảng ước tính
- Cập nhật dữ liệu mới nhất có thể (không dùng dữ liệu quá 12 tháng với thị trường trading)
- Đánh dấu các con số cần xác minh thêm bằng `[CẦN VERIFY]`

---

## 6. Output Template

### 6.1 Cấu Trúc Báo Cáo Thị Trường

```markdown
# Báo Cáo Nghiên Cứu Thị Trường
**Ngày**: [YYYY-MM-DD]
**Phân khúc**: [tên phân khúc]
**Sản phẩm**: [tên sản phẩm]
**Khu vực**: [Việt Nam / ĐNA / Toàn cầu]

## 1. Tổng Quan Thị Trường
- Quy mô (TAM/SAM/SOM):
  - TAM: [số người]
  - SAM: [số người]
  - SOM: [số người]
- Tốc độ tăng trưởng: [X%/năm]
- Giai đoạn thị trường: [Mới nổi / Tăng trưởng / Trưởng thành / Bão hòa]

## 2. Xu Hướng Chính
1. [Xu hướng 1 - mô tả + tác động]
2. [Xu hướng 2 - mô tả + tác động]
3. [Xu hướng 3 - mô tả + tác động]

## 3. Bản Đồ Đối Thủ
| Đối thủ | Phân khúc | Điểm mạnh | Điểm yếu | Mức đe dọa (1-5) |
|---------|----------|-----------|---------|-------------------|
| ...     | ...      | ...       | ...     | ...               |

## 4. SWOT Snapshot
- **Strengths** (nội tại, với phân khúc này): ...
- **Weaknesses** (nội tại): ...
- **Opportunities** (từ thị trường): ...
- **Threats** (từ thị trường): ...

## 5. Opportunity Score: [1-10]/10
- Lý do: [giải thích ngắn gọn]

## 6. 3 Insight Quan Trọng Nhất
1. ...
2. ...
3. ...

## 7. Đề Xuất
- **Quyết định**: GO / NO-GO / WAIT
- **Nếu GO**: [kênh, phân khúc, message khởi đầu]
- **Bước tiếp theo**: [skill nào nên gọi tiếp theo]

## 8. Data Sources
- [Nguồn 1] — truy cập [ngày]
- [Nguồn 2] — truy cập [ngày]
- ...

## 9. Giả Định & Hạn Chế
- ...
```

### 6.2 Cách Tính Opportunity Score (1-10)

| Tiêu chí | Trọng số | Điểm (1-10) | Điểm × Trọng số |
|----------|---------|-------------|-----------------|
| Quy mô thị trường (SOM) | 25% | | |
| Tốc độ tăng trưởng | 20% | | |
| Cạnh tranh (càng ít càng tốt) | 20% | | |
| Fit với sản phẩm Hùng | 20% | | |
| Rào cản gia nhập | 15% | | |
| **Tổng** | **100%** | | **[score]/10** |

- **9-10**: Cơ hội vàng — ưu tiên số 1
- **7-8**: Cơ hội tốt — nên làm, cần kế hoạch
- **5-6**: Cân nhắc — cần thêm dữ liệu hoặc thời điểm tốt hơn
- **3-4**: Rủi ro cao — thường là NO-GO trừ khi có lý do đặc biệt
- **1-2**: Tránh — không đáng đầu tư

---

## 7. Checklist

Trước khi kết thúc bất kỳ nghiên cứu thị trường nào, xác nhận từng mục sau:

### Dữ Liệu Thị Trường
- [ ] Đã tính TAM / SAM / SOM với giả định rõ ràng?
- [ ] Đã kiểm tra Google Trends cho ít nhất 3 từ khóa?
- [ ] Đã trích dẫn ít nhất 3 data source?
- [ ] Đã đánh dấu các con số cần verify thêm?

### Phân Tích Đối Thủ
- [ ] Đã phân tích ít nhất 3 competitor?
- [ ] Đã map competitor lên bản đồ 2 trục (giá cả × giá trị)?
- [ ] Đã xác định lợi thế cạnh tranh của Hùng trong phân khúc này?

### Xu Hướng & Cơ Hội
- [ ] Đã nhận diện ít nhất 3 xu hướng ảnh hưởng đến phân khúc?
- [ ] Đã phân biệt xu hướng ngắn hạn (fad) và dài hạn (trend)?
- [ ] Đã đánh giá rủi ro từ scam và mất niềm tin thị trường?

### Output
- [ ] Đã viết báo cáo theo Output Template?
- [ ] Đã cho Opportunity Score 1-10?
- [ ] Đã nêu 3 insight quan trọng nhất?
- [ ] Đã có đề xuất GO / NO-GO / WAIT?

### Tích Hợp
- [ ] Output này sẵn sàng làm input cho icp-persona-design?
- [ ] Output này sẵn sàng làm input cho positioning?
- [ ] Output này sẵn sàng làm input cho offer-design?

---

## 8. Tích Hợp Với Các Skill Khác

Market Research là skill nền tảng — output của nó là input cho nhiều skill khác trong hệ sinh thái:

```
market-research (SKILL NÀY)
        │
        ├──► icp-persona-design    → "Với TAM/SAM/SOM này, ICP nên là ai?"
        ├──► positioning           → "Với competitor landscape này, position ở đâu?"
        ├──► offer-design          → "Với cơ hội này, offer nên thiết kế ra sao?"
        ├──► hormozi-value-equation → "Giá trị offer có đủ hấp dẫn cho phân khúc này không?"
        └──► vietnam-market-localization → "Có yếu tố văn hóa nào cần lưu ý không?"
```

**Nguyên tắc tích hợp**:
- Luôn ghi rõ trong output: "Kết quả này dùng cho [tên skill tiếp theo]"
- Dữ liệu từ market-research phải đủ chi tiết để skill tiếp theo dùng ngay (không cần research lại)
- Nếu phát hiện gap trong dữ liệu → ghi chú rõ để skill tiếp theo biết cần bổ sung gì

---

## 9. Vietnam-Specific Considerations

### 9.1 Sàn Giao Dịch & Broker

- **Phái sinh Việt Nam**: VPS (lớn nhất), HSC, SSI, MBS — thị trường phái sinh VN30F1M rất sôi động, phù hợp mở rộng sản phẩm
- **CFD Broker quốc tế**: XM, Exness, IC Markets phổ biến tại VN — phần lớn trader Việt dùng MT4/MT5 qua các broker này
- **Crypto**: Binance, OKX, Bybit — cộng đồng crypto trader Việt rất đông, nhưng rủi ro pháp lý
- **Lưu ý pháp lý**: Forex retail tại Việt Nam chưa được cấp phép chính thức. Cần thận trọng trong marketing, tránh khẳng định "được cấp phép" khi không có.

### 9.2 Tâm Lý Thị Trường

- **Sợ scam là rào cản số 1**: Thị trường ngập bot scam, tín hiệu lừa đảo → minh bạch là vũ khí marketing mạnh nhất
- **Tâm lý "làm giàu nhanh"**: Nhiều người vào trading với kỳ vọng phi thực tế → cần giáo dục + quản lý kỳ vọng
- **Thích miễn phí trước, trả tiền sau**: Văn hóa "dùng thử" rất mạnh → cần freemium, demo, trial
- **Niềm tin qua người quen**: Người Việt tin recommendation từ bạn bè/group hơn quảng cáo → cần affiliate, referral

### 9.3 Kênh Tiếp Cận Đặc Thù

| Kênh | Đặc điểm | Phù hợp cho |
|------|---------|-------------|
| **Zalo** | App nhắn tin số 1 Việt Nam, group đến 1000 thành viên | CSKH, community building, support |
| **Group Facebook** | Group trading VN có hàng chục đến hàng trăm nghìn thành viên | Top-of-funnel, awareness, trust building |
| **YouTube** | Kênh học tập phổ biến (tutorial, live trading) | Content marketing, education, authority |
| **TikTok** | Đang bùng nổ với nội dung tài chính ngắn | Viral, young audience, awareness |
| **Telegram** | Phổ biến trong cộng đồng crypto/trading VN | Premium group, tín hiệu, VIP |

### 9.4 Dữ Liệu Nhân Khẩu Học Trader Việt Nam

- **Độ tuổi chính**: 22-40 tuổi (Gen Z + Millennials)
- **Giới tính**: ~85% nam, nhưng nữ đang tăng
- **Nghề nghiệp**: Văn phòng, IT, kinh doanh tự do, sinh viên
- **Thu nhập**: Đa dạng, từ 5-30M/tháng — phân khóa học theo mức giá
- **Trình độ**: Phần lớn là trader tay (manual), ít người biết code → cơ hội cho giải pháp no-code/low-code
- **Thành phố chính**: HCM (40%), Hà Nội (30%), Đà Nẵng và các tỉnh khác (30%)

---

## 10. Quy Trình Làm Việc Của Agent

### Khi Được Gọi

1. **Tiếp nhận yêu cầu**: Xác định market_query, product_category, region
2. **Web Search**: Dùng `web_search` để thu thập dữ liệu thị trường mới nhất
3. **Tính TAM/SAM/SOM**: Áp dụng framework Mục 2, ghi rõ giả định
4. **Phân tích đối thủ**: Map ít nhất 3-5 competitor, xác định vị trí của Hùng
5. **Phân tích xu hướng**: Google Trends + industry report
6. **Tổng hợp báo cáo**: Viết theo Output Template (Mục 6)
7. **Cho điểm cơ hội**: Tính Opportunity Score và giải thích
8. **Đề xuất hành động**: GO / NO-GO / WAIT + next steps

### Nguyên Tắc Làm Việc

- **Luôn dùng web_search** — không dựa vào kiến thức cũ vì thị trường trading thay đổi nhanh
- **Minh bạch về dữ liệu** — luôn ghi rõ nguồn, ngày, và mức độ tin cậy
- **Số liệu cụ thể** — không mơ hồ; nếu không có số chính xác thì cho khoảng ước tính
- **So sánh với quốc tế** khi có thể — để thấy vị thế của Việt Nam
- **Kết nối với các skill khác** — output phải đủ chi tiết để icp-persona-design, positioning, offer-design dùng ngay
- **Ngôn ngữ rõ ràng** — dùng tiếng Việt, hạn chế jargon, giải thích thuật ngữ khi cần

---

## 11. Tài Liệu Tham Khảo

- **$100M Offers** — Alex Hormozi: Chương về Market Research & TAM/SAM/SOM
- **MQL5.com** — Dữ liệu cộng đồng, marketplace, signals
- **Google Trends** — trends.google.com
- **Meta Ads Manager** — Audience Insights cho thị trường Việt Nam
- **Tài liệu nội bộ**: `references/products/` — mô tả chi tiết sản phẩm của Hùng
- **Competitor Analysis**: `references/competitors/` — phân tích đối thủ chi tiết
- **Vietnam Market Data**: `references/vietnam-market/` — dữ liệu thị trường Việt Nam

---

## Ghi Chú Phiên Bản

- **1.0.0-dev**: Phiên bản khởi tạo — khung nghiên cứu thị trường cho Auto & AI Trading. Các con số TAM/SAM/SOM là ước tính ban đầu, cần cập nhật với dữ liệu thực tế từ `web_search` trong mỗi lần chạy. Cần bổ sung case study thực tế và dữ liệu cập nhật theo thời gian.
