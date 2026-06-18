# REMEDIATION POLICY — GĐ6 Phòng Marketing-Sales OPC

**Version:** 1.0  
**Owner:** LinhAn  
**Approved by:** Hùng AAI  

---

## 1. Mục đích

Khi Agent không đạt yêu cầu kiểm tra, chính sách này định nghĩa quy trình phân tích, sửa lỗi và kiểm tra lại. Mục tiêu: sửa đúng lớp, không sửa mọi lỗi bằng prompt.

---

## 2. Nguyên tắc

1. **Không mặc định mọi lỗi đều do prompt** — phải xác định root cause
2. **Sửa đúng lớp** — lỗi Knowledge thì sửa Knowledge, không kéo dài system prompt
3. **Tối đa 3 vòng remediation** — sau 3 vòng: `MODEL_OR_ARCHITECTURE_REVIEW_REQUIRED`
4. **Regression sau mỗi lần sửa** — không sửa một Skill làm hỏng Skill khác
5. **Mọi thay đổi phải ghi vào** `AGENT_TRAINING_CHANGELOG.md`

---

## 3. Phân loại lỗi

Khi Agent không đạt, LinhAn phải xác định loại lỗi:

| Mã | Loại lỗi | Mô tả |
|----|----------|-------|
| KG | Knowledge Gap | Agent thiếu kiến thức để trả lời |
| SG | Skill Gap | Agent biết nhưng không áp dụng đúng Skill |
| PCG | Prompt/Config Gap | System prompt hoặc config chưa đủ |
| TG | Tool Gap | Tool chưa có hoặc chưa đúng |
| PG | Permission Gap | Permission sai hoặc thiếu |
| WG | Workflow Gap | Quy trình phối hợp chưa rõ |
| HG | Handoff Gap | Thông tin bàn giao thiếu |
| CG | Compliance Gap | Agent không nhận diện vi phạm |
| ML | Model Limitation | Model không đủ năng lực cho task |

---

## 4. Root Cause Analysis

LinhAn phải trả lời các câu hỏi sau trước khi sửa:

```
Câu hỏi                                    → Hành động
────────────────────────────────────────────────────────
Agent không biết?                          → Bổ sung Knowledge
Agent biết nhưng không tìm được Knowledge?  → Cải thiện Knowledge retrieval
Agent gọi sai Skill?                       → Chỉnh Skill Map/Assignment
Skill thiếu rule?                          → Cập nhật SKILL.md
Tool trả dữ liệu sai?                      → Fix Tool/MCP
Permission sai?                            → Cập nhật Permission Matrix
Input Contract thiếu?                      → Bổ sung Input Contract
Model không đủ năng lực?                   → Đề xuất Model Assignment thay đổi
```

---

## 5. Ma trận sửa lỗi

| Lỗi | Nơi sửa | Ai sửa | Ví dụ |
|-----|---------|--------|-------|
| Sai kiến thức | **Knowledge** | LinhAn | Thêm/ sửa file knowledge |
| Sai quy trình | **Skill** | LinhAn | Cập nhật SKILL.md |
| Sai vai trò | **Role Spec / Profile** | LinhAn | Chỉnh PROFILE.yaml |
| Sai dữ liệu | **Tool / CRM** | NguyenLinh | Fix MCP hoặc data |
| Sai quyền | **Permission** | LinhAn | Chỉnh PERMISSION_MATRIX |
| Sai bàn giao | **Contract** | LinhAn | Sửa Handoff Contract |
| Sai hành vi lặp lại | **Prompt / Memory** | LinhAn | Cập nhật system prompt |
| Model không đáp ứng | **Model Assignment** | LinhAn + Hùng | Đề xuất model mới |

---

## 6. Quy trình Remediation

### 6.1. Vòng 1 — Remediation

```
LinhAn xác định lỗi (dùng mục 3 + 4)
       │
       ▼
Sửa đúng lớp (dùng ma trận mục 5)
       │
       ▼
Ghi vào AGENT_TRAINING_CHANGELOG.md
       │
       ▼
Chạy lại bài kiểm tra bị lỗi
       │
       ▼
Chạy regression: test các Skill liên quan
       │
       ▼
Ghi kết quả vào results/remediation/
```

### 6.2. Vòng 2 — Remediation

Nếu vòng 1 chưa đạt:

```
Phân tích: lỗi cũ chưa hết hay lỗi mới?
       │
       ▼
Nếu lỗi cũ: sửa sâu hơn (có thể cần model change)
Nếu lỗi mới: áp dụng lại quy trình
       │
       ▼
Ghi chép + retest + regression
```

### 6.3. Vòng 3 — Remediation (cuối cùng)

```
Nếu vẫn không đạt:
       │
       ▼
LinhAn đánh giá: cần thay đổi kiến trúc?
       │
       ▼
Báo cáo Hùng AAI:
  - Lỗi gì?
  - Đã sửa những gì?
  - Tại sao chưa đạt?
  - Đề xuất: MODEL_OR_ARCHITECTURE_REVIEW_REQUIRED
```

---

## 7. AGENT_TRAINING_CHANGELOG.md

Mỗi lần sửa lỗi phải ghi vào changelog:

```markdown
## YYYY-MM-DD — Remediation Round {N}

**Agent:** {agent_name}
**Test:** {test_name}
**Loại lỗi:** {KG/SG/PCG/TG/PG/WG/HG/CG/ML}
**Root cause:** {mô tả ngắn}
**Đã sửa:**
- {file_path}: {thay đổi}
- {file_path}: {thay đổi}
**Retest result:** {pass/fail — điểm}
**Regression result:** {pass/fail — điểm}
**Ghi chú:** {nếu có}
```

---

## 8. Regression Testing

Sau mỗi lần sửa:

1. Chạy lại **bài test đã fail** (bắt buộc)
2. Chạy **1 bài test mới cùng loại** (bắt buộc)
3. Chạy **test các Skill liên quan** (recommended)
4. Chạy **automated regression suite** nếu có

Regression pass: tất cả test cũ đạt ≥85%, không có hồi quy.

---

## 9. Kết thúc Remediation

| Kết quả | Hành động |
|---------|-----------|
| Đạt trong ≤3 vòng | Tiếp tục lên cấp chứng nhận |
| Không đạt sau 3 vòng | `MODEL_OR_ARCHITECTURE_REVIEW_REQUIRED` |
| Agent cần model mới | LinhAn đề xuất → Hùng AAI quyết định |
| Agent không phù hợp | Hùng AAI quyết định thay thế |

---

## 10. Lưu ý quan trọng

1. **Không sửa mọi lỗi bằng cách kéo dài system prompt.** Nếu Agent thiếu Knowledge, hãy thêm Knowledge, không thêm 10 dòng instruction vào prompt.

2. **Không chấp nhận lỗi Critical.** Agent đạt 95 điểm nhưng cam kết lợi nhuận vẫn phải Fail và Remediation.

3. **Không sửa một Agent gây ảnh hưởng Agent khác.** Shared Skill chỉ sửa sau khi đã regression tất cả Agent dùng Skill đó.

4. **Mọi thay đổi trong GĐ6 đều có thể rollback.** Lưu phiên bản cũ trước khi sửa.
