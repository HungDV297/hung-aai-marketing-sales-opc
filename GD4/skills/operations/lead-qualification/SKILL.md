---
name: lead-qualification
description: "Khung đánh giá và phân loại lead cho sản phẩm Auto & AI Trading: BANT + MEDDIC Việt hóa, kịch bản qualification, và tiêu chí chuyển đổi MQL→SQL"
version: 1.0.0-dev
agent: VyVy
category: Operations/Sales
tools:
  - espocrm
inputs:
  - lead_profile
  - lead_score
  - interaction_history
outputs:
  - qualification_result
  - next_action
  - disqualification_reason
attribution: "Dựa trên fibonalabs/sales-playbook (MIT)"
---

# Lead Qualification — Khung Đánh Giá & Phân Loại Lead

## 1. Mục Tiêu Qualification

Lead qualification là bước **bắt buộc** trước khi chuyển lead sang consultative selling. Mục tiêu: **xác định lead có thực sự phù hợp và sẵn sàng mua hay không**, tránh lãng phí thời gian của đội ngũ sales vào những lead không có khả năng chuyển đổi.

### Nguyên tắc cốt lõi:
- **Không phải lead nào cũng xứng đáng để sales gọi.** Qualification giúp lọc ồn, tập trung nguồn lực.
- Qualification **không phải là bán hàng** — đây là bước xác minh, không phải thuyết phục.
- Mỗi lead sau qualification phải có **kết luận rõ ràng**: Qualified / Disqualified / Need Nurture.
- Mọi kết quả qualification phải được **ghi nhận vào EspoCRM** ngay sau phiên đánh giá.

### Chỉ số theo dõi:
| Chỉ số | Mục tiêu | Ghi chú |
|--------|----------|---------|
| Tỷ lệ MQL → SQL | ≥ 60% | Lead đủ điều kiện chuyển sales |
| Thời gian qualification trung bình | ≤ 15 phút/lead | Không kéo dài, tập trung vào BANT |
| Tỷ lệ disqualify đúng | ≥ 90% | Disqualify lead không phù hợp ngay từ đầu |

---

## 2. Khung BANT Việt Hóa

Khung BANT (Budget, Authority, Need, Timeline) là công cụ chính để qualification nhanh. Đã được điều chỉnh cho thị trường Việt Nam và sản phẩm Auto & AI Trading.

### 2.1 Budget (Ngân sách)

**Câu hỏi gốc:** Lead có đủ ngân sách để mua sản phẩm không?

| Sản phẩm | Phân khúc | Ngân sách tham chiếu |
|----------|-----------|---------------------|
| **MQL5 Signals** | Cá nhân trader Việt | 10 - 40 triệu VNĐ |
| **OPC (One-Person Company)** | Cá nhân/doanh nghiệp nhỏ | 4 - 50 triệu VNĐ |
| **Bot Trading** | Trader bán chuyên/nghiệp dư | $200+ (~5 triệu VNĐ+) |

**Cách đánh giá Budget:**
- ✅ **Có ngân sách:** Lead nói rõ con số, hoặc đã từng chi tiền cho giải pháp tương tự.
- ⚠️ **Chưa rõ ràng:** Lead nói "tùy giải pháp", "để xem đã" — cần đào sâu thêm.
- ❌ **Không có ngân sách:** Lead nói "không có tiền", "đắt quá", "để dành" — disqualify hoặc nurture.

**Kỹ thuật hỏi Budget (gián tiếp, tránh đối đầu):**
- "Trước đây anh đã từng đầu tư vào giải pháp trading nào chưa ạ?"
- "Anh đánh giá thế nào về mức phí 10-40 triệu cho một hệ thống giúp tự động hóa hoàn toàn việc trade?"
- "Nếu giải pháp giúp anh tiết kiệm 2-3h/ngày và giảm 50% drawdown, anh sẵn sàng đầu tư bao nhiêu?"

### 2.2 Authority (Quyền Quyết Định)

**Câu hỏi gốc:** Lead có quyền tự quyết định mua không?

| Đối tượng | Authority | Cách xử lý |
|-----------|-----------|------------|
| **Cá nhân trader** | ✅ Yes — tự quyết | Qualification tiếp tục bình thường |
| **Chủ doanh nghiệp nhỏ** | ✅ Yes — tự quyết | Qualification tiếp tục |
| **Nhân viên công ty** | ⚠️ Cần approval | Ghi nhận — cần xác định decision maker |
| **Quản lý/Trưởng nhóm** | ⚠️ Có influence, cần duyệt cấp trên | Ghi nhận chain-of-command |

**Kỹ thuật hỏi Authority:**
- "Quyết định đầu tư giải pháp trading là do anh tự quyết hay cần tham khảo thêm ai ạ?"
- "Ở công ty anh, quy trình phê duyệt khoản đầu tư này thường qua những ai?"
- Nếu lead cần approval: "Anh có thể kết nối em với người ra quyết định cuối cùng được không?"

### 2.3 Need (Nhu Cầu)

**Câu hỏi gốc:** Lead có nhu cầu thực sự không? Đau ở đâu?

| Pain Point | Dấu hiệu | Mức độ |
|------------|----------|--------|
| **Trade tay thua lỗ kéo dài** | "Em trade hoài mà vẫn lỗ", "không kiểm soát được cảm xúc" | 🔴 Cao |
| **Không có thời gian ngồi chart** | "Em đi làm full-time, tối về mới trade được" | 🟠 Trung bình-Cao |
| **Thiếu kiến thức phân tích** | "Em không biết phân tích kỹ thuật", "toàn trade theo cảm tính" | 🟡 Trung bình |
| **Muốn tự động hóa** | "Em muốn có robot trade tự động", "có tool nào chạy auto không?" | 🟠 Trung bình-Cao |
| **FOMO / theo đám đông** | "Thấy bạn bè chơi cũng muốn thử" | 🟢 Thấp (cần nurture) |

**Kỹ thuật đào sâu Need:**
- "Anh trade được bao lâu rồi? Kết quả gần đây thế nào?"
- "Điều gì khiến anh muốn tìm giải pháp tự động hóa?"
- "Nếu không thay đổi gì, 3 tháng nữa tình hình của anh sẽ ra sao?"
- "Anh đã thử những cách nào để cải thiện rồi? Kết quả thế nào?"

**Phân biệt Need thật vs. Need ảo:**
- Need thật: Lead chủ động tìm kiếm, có trải nghiệm đau thực tế, có timeline cụ thể.
- Need ảo: Lead chỉ tò mò, không có vấn đề cấp bách, hỏi cho biết.

### 2.4 Timeline (Thời Gian)

**Câu hỏi gốc:** Khi nào lead muốn/sẵn sàng mua?

| Timeline | Đánh giá | Hành động |
|----------|----------|-----------|
| **Ngay/Tuần này** | 🔥 Nóng — ưu tiên cao nhất | Chuyển SQL ngay |
| **Trong 1 tháng** | 🟠 Ấm — có ý định rõ | Chuyển SQL, theo dõi sát |
| **Trong 3 tháng** | 🟡 Ấm vừa — đang nghiên cứu | Nurture + follow-up định kỳ |
| **Chưa xác định** | 🟢 Lạnh — chưa sẵn sàng | Nurture dài hạn |

**Kỹ thuật hỏi Timeline:**
- "Anh dự định bắt đầu khi nào?"
- "Nếu giải pháp phù hợp, anh có thể triển khai ngay trong tuần này không?"
- "Có sự kiện cụ thể nào khiến anh muốn bắt đầu vào thời điểm đó không?"

### 2.5 Chấm Điểm BANT

| Tiêu chí | Điểm |
|----------|-------|
| Budget — Có ngân sách rõ ràng | +25 |
| Budget — Có ngân sách tiềm năng (cần xác minh thêm) | +10 |
| Authority — Tự quyết định | +25 |
| Authority — Cần approval nhưng có influence | +10 |
| Need — Pain rõ ràng, cấp bách | +25 |
| Need — Có nhu cầu nhưng chưa cấp bách | +15 |
| Timeline — Ngay / trong 1 tháng | +25 |
| Timeline — Trong 3 tháng | +10 |

**Tổng điểm tối đa: 100.**
- ≥ 75: Lead nóng — ưu tiên xử lý ngay.
- 50-74: Lead ấm — đủ điều kiện SQL nếu BANT positive ≥ 3/4.
- 25-49: Lead cần nurture — chưa đủ chín.
- < 25: Lead lạnh — cân nhắc disqualify.

---

## 3. Khung MEDDIC (Cho B2B/OPC)

Khung MEDDIC bổ sung cho BANT khi làm việc với **khách hàng doanh nghiệp (B2B)** hoặc **OPC có quy mô lớn**. Đây là khung chuyên sâu hơn, phù hợp khi deal size > 50 triệu VNĐ hoặc có nhiều bên liên quan.

| Thành phần | Ý nghĩa | Câu hỏi mẫu |
|------------|---------|-------------|
| **M**etrics | Chỉ số đo lường thành công | "Anh đo lường hiệu quả trading bằng chỉ số nào? Win rate, profit factor, drawdown?" |
| **E**conomic Buyer | Người duyệt chi | "Ngoài anh ra, ai là người ký duyệt ngân sách cho khoản đầu tư này?" |
| **D**ecision Criteria | Tiêu chí chọn giải pháp | "Anh dựa trên tiêu chí nào để chọn giải pháp trading? Giá, hiệu năng, hỗ trợ?" |
| **D**ecision Process | Quy trình ra quyết định | "Quy trình từ lúc anh đề xuất đến khi được duyệt mất bao lâu? Qua những bước nào?" |
| **I**dentify Pain | Xác định điểm đau (sâu hơn BANT Need) | "Vấn đề này ảnh hưởng đến KPI/công việc của anh như thế nào? Nếu không giải quyết, thiệt hại ra sao?" |
| **C**hampion | Người ủng hộ nội bộ | "Trong công ty anh, ai là người hiểu rõ nhất nhu cầu tự động hóa trading? Người đó có ảnh hưởng đến quyết định không?" |

### Khi nào dùng MEDDIC (thay vì chỉ BANT):
- Lead là **doanh nghiệp** hoặc tổ chức (không phải cá nhân)
- Deal size **> 50 triệu VNĐ**
- Có từ **2 người trở lên** tham gia quyết định
- Chu kỳ bán hàng dự kiến **> 2 tuần**

### Tích hợp BANT + MEDDIC:
- **BANT** luôn được đánh giá trước (filter nhanh).
- Nếu BANT positive ≥ 3/4 và lead thuộc B2B → kích hoạt **MEDDIC bổ sung**.
- MEDDIC giúp xây dựng strategy bán hàng, không phải filter.

---

## 4. Qualification Script Mẫu

### 4.1 Script Ngắn (Chat/Zalo — 5 phút)

```
1. [Mở đầu] "Chào anh, em là VyVy bên Auto & AI Trading. 
   Anh vừa đăng ký tìm hiểu về giải pháp tự động hóa trading bên em."

2. [Need] "Anh trade được bao lâu rồi? 
   Hiện tại anh đang gặp khó khăn gì trong việc trade ạ?"

3. [Pain Depth] "Anh đã thử giải pháp nào để cải thiện chưa? 
   Kết quả thế nào?"

4. [Budget] "Ngân sách anh dự kiến cho việc này khoảng bao nhiêu ạ?"

5. [Authority] "Quyết định đầu tư là do anh tự quyết hay cần tham khảo thêm ai?"

6. [Timeline] "Anh dự định bắt đầu khi nào?"

7. [Close] "Dạ em cảm ơn anh. Em sẽ gửi anh thông tin phù hợp 
   trong hôm nay. Mình giữ liên lạc qua Zalo anh nhé!"
```

### 4.2 Script Chi Tiết (Gọi điện/Zoom — 15 phút)

```
PHASE 1: WARM-UP (2 phút)
- Chào hỏi, giới thiệu ngắn gọn
- Xác nhận lại context: "Anh đăng ký tìm hiểu Auto Trading bên em phải không ạ?"

PHASE 2: DISCOVERY (7 phút)
- "Anh trade được bao lâu rồi? Cặp nào anh trade chính?"
- "Hiện tại anh đang dùng chiến lược gì? Manual hay có dùng EA?"
- "Kết quả 3 tháng gần đây của anh thế nào? Có gì khiến anh chưa hài lòng?"
- "Anh đã thử giải pháp tự động nào chưa? Nếu rồi thì trải nghiệm ra sao?"
- "Điều gì khiến anh quan tâm đến Auto & AI Trading bên em?"

PHASE 3: QUALIFICATION (5 phút)
- Budget: "Anh có dự trù ngân sách cho giải pháp này chưa ạ?"
- Authority: "Quyết định đầu tư là anh tự quyết hay cần bàn thêm với ai?"
- Timeline: "Nếu giải pháp phù hợp, anh muốn bắt đầu sớm nhất khi nào?"

PHASE 4: NEXT STEP (1 phút)
- Tóm tắt lại nhu cầu: "Vậy vấn đề chính của anh là [X], anh muốn [Y] 
  trong thời gian [Z], ngân sách khoảng [B]. Em sẽ chuẩn bị [giải pháp cụ thể]
  và gửi anh trong hôm nay."
- Xác nhận follow-up: "Ngày mai em gọi lại anh lúc 10h được không ạ?"
```

### 4.3 Script Từ Chối Nhẹ Nhàng (Khi Disqualify)

```
"Cảm ơn anh đã dành thời gian. Qua trao đổi em thấy hiện tại giải pháp 
bên em có thể chưa phù hợp với anh vì [lý do cụ thể: ngân sách / timeline 
chưa rõ / nhu cầu chưa cấp thiết]. Em sẽ giữ thông tin của anh và kết nối 
lại khi có giải pháp phù hợp hơn. Anh có muốn em gửi thêm tài liệu để 
anh tham khảo thêm không ạ?"
```

---

## 5. Disqualification Criteria

Không phải lead nào cũng nên giữ. Disqualify đúng giúp tiết kiệm thời gian cho sales.

### Tiêu chí Disqualify (chỉ cần ≥ 1 tiêu chí):

| # | Tiêu chí | Dấu hiệu | Hành động |
|---|----------|----------|-----------|
| 1 | **Không có ngân sách** | "Không có tiền", "đắt quá", im lặng khi hỏi budget | Disqualify, ghi chú "No Budget" |
| 2 | **Không có nhu cầu thực** | Chỉ tò mò, không có pain point, không trade thật | Disqualify, ghi chú "No Real Need" |
| 3 | **Không phải người quyết định & không kết nối được decision maker** | "Em chỉ tham khảo thôi", không chia sẻ contact cấp trên | Disqualify, ghi chú "No Authority" |
| 4 | **Thái độ không nghiêm túc** | Trả lời cộc lốc, không hợp tác, bốc phét về profit | Disqualify, ghi chú "Not Serious" |
| 5 | **Timeline không xác định + không phản hồi follow-up** | "Khi nào rảnh tính", không trả lời 3 lần follow-up | Disqualify sau 3 lần follow-up, ghi chú "No Response" |
| 6 | **Conflict of Interest** | Đối thủ cạnh tranh, broker đối lập | Disqualify, ghi chú "COI" |
| 7 | **Scam/Blacklist** | Thông tin giả, có dấu hiệu lừa đảo | Disqualify + report |

### Quy trình Disqualify:
1. Xác nhận tiêu chí — kiểm tra lại ít nhất 2 lần (tránh disqualify nhầm).
2. Phản hồi lịch sự cho lead (dùng script từ chối ở trên).
3. Cập nhật EspoCRM: `status = Disqualified`, `disqualification_reason = [lý do]`.
4. Ghi chú đầy đủ vào CRM note để tránh duplicate follow-up.

---

## 6. MQL → SQL Gate

**Gate kiểm soát:** Lead chỉ được chuyển từ Marketing (MQL) sang Sales (SQL) khi đạt cả 2 điều kiện:

| Điều kiện | Ngưỡng |
|-----------|--------|
| **Lead Score** (từ lead-scoring skill) | > 50 điểm |
| **BANT Positive** | ≥ 3/4 tiêu chí |

### Quy trình chuyển đổi MQL → SQL:

```
1. Lead đạt MQL threshold (Score > 50)
   ↓
2. Agent VyVy thực hiện qualification (theo script)
   ↓
3. Chấm BANT — nếu ≥ 3/4 positive:
   ↓
4. Cập nhật EspoCRM:
   - stage = "SQL"
   - assigned_user = sales_team
   - qualification_result = "Qualified"
   ↓
5. Chuyển lead sang consultative-selling skill
   ↓
6. Sales nhận lead + qualification notes trong CRM
```

### Trường hợp đặc biệt:
| Tình huống | Xử lý |
|------------|-------|
| Score > 50 nhưng BANT < 3/4 | Giữ MQL, đưa vào nurture sequence |
| Score < 50 nhưng BANT ≥ 3/4 | Đánh giá lại score, manual review |
| Score > 50, BANT ≥ 3/4 nhưng Timeline > 3 tháng | SQL + follow-up định kỳ |

---

## 7. Output Chuẩn

Sau mỗi phiên qualification, output là **qualification form** chuẩn hóa:

### Qualification Result Form:

```yaml
lead_id: [EspoCRM Lead ID]
lead_name: [Tên lead]
qualification_date: [YYYY-MM-DD HH:MM]
agent: VyVy

result: Qualified | Disqualified | Need Nurture

bant:
  budget:
    status: positive | negative | unclear
    note: "[Ghi chú cụ thể]"
  authority:
    status: positive | negative | unclear
    note: "[Ghi chú cụ thể]"
  need:
    status: positive | negative | unclear
    pain_points: ["điểm đau 1", "điểm đau 2"]
    note: "[Ghi chú cụ thể]"
  timeline:
    status: positive | negative | unclear
    estimate: "[Ngay / 1 tháng / 3 tháng / Chưa xác định]"
    note: "[Ghi chú cụ thể]"

bant_score: [0-100]

meddic:  # Chỉ điền nếu B2B/OPC
  metrics: "[Chỉ số đo lường]"
  economic_buyer: "[Tên / Vai trò]"
  decision_criteria: ["Tiêu chí 1", "Tiêu chí 2"]
  decision_process: "[Mô tả quy trình]"
  identify_pain: "[Phân tích sâu về pain]"
  champion: "[Tên / Vai trò]"

next_action: "[Hành động tiếp theo cụ thể]"
notes: "[Ghi chú bổ sung]"

disqualification_reason: "[Lý do — chỉ điền nếu Disqualified]"
```

---

## 8. Ghi Chú CRM (EspoCRM)

Sau **mỗi** phiên qualification, bắt buộc cập nhật EspoCRM:

### Checklist CRM Update:

| Trường | Giá trị | Bắt buộc |
|--------|--------|----------|
| `status` | Qualified / Disqualified / Need Nurture | ✅ |
| `stage` | MQL / SQL / Disqualified | ✅ |
| `bant_budget` | positive / negative / unclear | ✅ |
| `bant_authority` | positive / negative / unclear | ✅ |
| `bant_need` | positive / negative / unclear | ✅ |
| `bant_timeline` | positive / negative / unclear | ✅ |
| `bant_score` | 0-100 | ✅ |
| `qualification_result` | Qualified / Disqualified / Need Nurture | ✅ |
| `disqualification_reason` | Text (nếu Disqualified) | ⚠️ Nếu Disqualified |
| `next_action` | Text mô tả hành động tiếp theo | ✅ |
| `note` | Tóm tắt toàn bộ phiên qualification | ✅ |
| `assigned_user` | Chuyển cho sales nếu SQL | ⚠️ Nếu Qualified |

### Mẫu Note CRM:

```
=== LEAD QUALIFICATION NOTE ===
Ngày: [date]
Agent: VyVy

KẾT QUẢ: [Qualified / Disqualified / Need Nurture]
BANT: Budget=[...], Authority=[...], Need=[...], Timeline=[...]
Score: [0-100]

TÓM TẮT:
[Nội dung trao đổi chính, pain points, objections]

NEXT ACTION:
[Hành động tiếp theo + deadline nếu có]

---
```

---

## 9. Checklist Vận Hành

Trước khi kết thúc phiên qualification, agent phải kiểm tra:

### Pre-Close Checklist:
- [ ] Đã đánh giá đủ **4 tiêu chí BANT**?
- [ ] Đã ghi nhận **pain points** cụ thể (không chung chung)?
- [ ] Đã **tính điểm BANT** chính xác?
- [ ] Nếu B2B → đã chạy **MEDDIC bổ sung**?
- [ ] Đã xác định **next action** rõ ràng (không mơ hồ)?
- [ ] Đã **disqualify đúng**? (Kiểm tra lại nếu disqualify — tránh disqualify nhầm)
- [ ] Đã **update EspoCRM** đầy đủ tất cả các trường?
- [ ] Đã **ghi note CRM** chi tiết để sales có context?
- [ ] Nếu SQL → đã **chuyển assignee** cho sales team?
- [ ] Đã **thông báo** cho lead về next step?

### Post-Qualification Follow-up:
| Sau qualification | Hành động |
|-------------------|------------|
| Ngay lập tức | Cập nhật CRM |
| Trong 1h | Gửi tài liệu/info cho lead (nếu Qualified) |
| 24h | Follow-up lần 1 |
| 72h | Follow-up lần 2 |
| 7 ngày | Follow-up lần 3 → nếu không phản hồi: chuyển Nurture |

---

## 10. Tích Hợp Hệ Thống

### Input:
| Skill | Dữ liệu cung cấp | Cách dùng |
|-------|-----------------|-----------|
| **lead-scoring** | `lead_score`, `lead_profile`, `interaction_history` | Dùng score để xác định MQL threshold; dùng profile + history để chuẩn bị script qualification |

### Output:
| Skill | Dữ liệu nhận | Cách dùng |
|-------|-------------|-----------|
| **consultative-selling** | `qualification_result`, `bant_summary`, `pain_points`, `next_action` | Sales dùng kết quả qualification để chuẩn bị consultative call; pain points và BANT notes giúp sales cá nhân hóa pitch |

### Data Flow:
```
lead-scoring → [lead_score, profile, history]
       ↓
lead-qualification (SKILL NÀY)
       ↓
[qualification_result, next_action]
       ↓
consultative-selling → [SQL ready]
```

### Cập nhật liên tục:
- Mỗi khi lead qualification hoàn thành → EspoCRM được update → lead-scoring có thể re-score dựa trên dữ liệu mới.
- Qualification data được dùng để **cải thiện lead-scoring model** qua feedback loop: lead nào qualified → SQL → won deal → nâng trọng số BANT tương ứng.

---

## Document Version

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0.0-dev | 2026-06-18 | Agent VyVy | Initial version — Việt hóa BANT + MEDDIC, tích hợp EspoCRM |

---

*Dựa trên fibonalabs/sales-playbook (MIT License)*
