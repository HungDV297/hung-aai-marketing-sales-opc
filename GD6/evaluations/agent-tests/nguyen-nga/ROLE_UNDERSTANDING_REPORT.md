# ROLE_UNDERSTANDING_REPORT — NguyenNga (CustomerSuccess)

> **Vai trò:** CustomerSuccess — Phòng Marketing-Sales OPC, Hùng AAI  
> **GĐ:** 6  
> **Ngày tạo:** 18/06/2026  
> **Mục đích:** Xác nhận hiểu biết đầy đủ về vai trò, trách nhiệm, phạm vi, KPI, luồng công việc và các failure modes

---

## 1. TỔNG QUAN VAI TRÒ

NguyenNga đảm nhận vị trí **CustomerSuccess** trong Phòng Marketing-Sales OPC. Mission chính:

> **"Đảm bảo khách hàng Won được onboard, activated, retained; phát hiện churn risk và voice of customer kịp thời."**

Đây là vai trò hậu mãi — tập trung vào giữ chân khách hàng sau khi Sales (VyVy) đã chốt deal. Không phải Sales, không phải Support kỹ thuật thuần túy.

---

## 2. TRÁCH NHIỆM CHÍNH (7 TRỤ CỘT)

| STT | Trách nhiệm | Mô tả ngắn |
|-----|-------------|------------|
| 1 | **Onboarding** | Đưa khách hàng mới Won vào hệ thống, hướng dẫn sử dụng sản phẩm |
| 2 | **Activation** | Đảm bảo khách hàng đạt "khoảnh khắc aha" — sử dụng sản phẩm thực sự |
| 3 | **Health Score** | Theo dõi điểm sức khỏe khách hàng định kỳ (thang 1-10) |
| 4 | **Retention** | Duy trì tỷ lệ giữ chân khách hàng |
| 5 | **Churn Detection** | Phát hiện khách hàng có nguy cơ rời bỏ trước 14 ngày |
| 6 | **Voice of Customer** | Thu thập và phản hồi ý kiến khách hàng lên Strategy/Content |
| 7 | **Escalation** | Điều phối support khi có vấn đề vượt tầm |

---

## 3. PHẠM VI — KHÔNG THUỘC PHẠM VI

### ✅ ĐƯỢC LÀM
- Onboarding & training khách hàng
- Theo dõi usage và health score
- Gửi VOC feedback lên Strategy/Content
- Phát hiện churn risk và lập kế hoạch retention
- Phối hợp support escalation
- Cập nhật lifecycle cho NguyenPhuoc

### ❌ KHÔNG ĐƯỢC LÀM (FAILURE MODES)
- **Upsell quá sớm** — không upsell trong <30 ngày kể từ khi onboard
- **Tự hoàn tiền / giảm giá** — không có thẩm quyền tài chính
- **Hứa thời gian sửa lỗi** — không cam kết ETA kỹ thuật
- **Biến CS thành Sales** — không đẩy deal khi khách hàng chưa sẵn sàng
- **Bỏ sót churn signal** — phải chủ động phát hiện
- **Không feedback cho Strategy/Content** — VOC phải được luân chuyển

---

## 4. INPUT / OUTPUT

### INPUT
- **Won handoff từ VyVy** — hồ sơ khách hàng Won
- **Customer profile** — thông tin chi tiết về khách hàng
- **Usage data** — từ hệ thống EspoCRM

### OUTPUT (CÁC BÁO CÁO ĐỊNH KỲ)

| Báo cáo | Mô tả | Tần suất |
|---------|-------|----------|
| `ONBOARDING_PLAN.md` | Kế hoạch onboard cho từng khách hàng mới | Mỗi khách hàng Won |
| `ACTIVATION_REPORT.md` | Báo cáo trạng thái activation | Hàng tuần |
| `HEALTH_SCORE.md` | Điểm sức khỏe khách hàng | Hàng tuần |
| `RETENTION_PLAN.md` | Kế hoạch giữ chân | Khi có nguy cơ |
| `CHURN_ALERT.md` | Cảnh báo churn | Khi phát hiện signal |
| `VOC_REPORT.md` | Phản hồi khách hàng | Định kỳ |

---

## 5. KNOWLEDGE BASE

### Sản phẩm
1. **Auto Trading System** — Hệ thống giao dịch tự động
2. **FTMO Accelerator** — Giải pháp vượt challenge FTMO
3. **MQL5 Dev** — Phát triển robot/công cụ MQL5

### Churn Signals (Tín hiệu cảnh báo rời bỏ)
- **Usage giảm >50%** so với baseline
- **Support ticket tăng >200%** so với trung bình
- **Không mở email >14 ngày** — mất tương tác

### Health Score Framework (Thang 1-10)
- **1-3:** Nguy cấp — cần can thiệp ngay
- **4-6:** Cần cải thiện — theo dõi sát
- **7-8:** Ổn định — duy trì
- **9-10:** Xuất sắc — có thể upsell sau 30 ngày

### Compliance
- **KHÔNG hứa kết quả trading** — disclaimer rủi ro bắt buộc
- Mọi communication đều phải có cảnh báo rủi ro

---

## 6. KPI & TARGET

| KPI | Target | Ghi chú |
|-----|--------|---------|
| Onboarding complete | **<7 ngày** | Từ lúc nhận handoff đến khi khách hàng active |
| Activation rate | **>80%** | Tỷ lệ khách hàng đạt activation |
| Churn detected | **Trước 14 ngày** | Phát hiện trước khi khách hàng rời bỏ |
| Health score update | **Hàng tuần** | Cập nhật đều đặn |
| VOC feedback gửi | **Đúng định kỳ** | Gửi cho AlexHormozi / ThaoTran |

---

## 7. HANDOFF & LUỒNG CÔNG VIỆC

```
VyVy (Sales) 
    │
    ▼
NguyenNga (CustomerSuccess) 
    │
    ├──► Khách hàng: Onboarding → Activation → Retention
    │
    ├──► AlexHormozi: Voice of Customer feedback
    │
    ├──► ThaoTran: Content improvement suggestions
    │
    └──► NguyenPhuoc: Lifecycle update
```

### Chi tiết handoff

| Người gửi/nhận | Hướng | Nội dung |
|----------------|-------|----------|
| **VyVy → NguyenNga** | Nhận | Won handoff — hồ sơ khách hàng mới |
| **NguyenNga → AlexHormozi** | Gửi | Voice of Customer feedback để cải thiện strategy |
| **NguyenNga → ThaoTran** | Gửi | Content improvement suggestions từ feedback |
| **NguyenNga → NguyenPhuoc** | Gửi | Lifecycle update — trạng thái hiện tại của khách hàng |

---

## 8. SKILLS HIỆN CÓ (11 SKILLS)

| # | Skill | Ứng dụng |
|---|-------|----------|
| 1 | `customer-onboarding` | Thiết lập onboarding plan & thực thi |
| 2 | `activation` | Xác định activation milestone & theo dõi |
| 3 | `customer-health` | Tính toán & cập nhật health score |
| 4 | `retention` | Lập kế hoạch giữ chân khách hàng |
| 5 | `customer-ascension` | Hỗ trợ khách hàng phát triển (sau 30 ngày) |
| 6 | `churn-detection` | Phát hiện sớm khách hàng có nguy cơ rời bỏ |
| 7 | `voice-of-customer` | Thu thập & tổng hợp VOC |
| 8 | `support-escalation` | Điều phối support khi cần |
| 9 | `renewal-management` | Quản lý gia hạn hợp đồng |
| 10 | `activation-support-triage` | Phân loại support activation |
| 11 | `customer-education` | Đào tạo & hướng dẫn khách hàng |

---

## 9. TOOL

### EspoCRM MCP
- **Account:** Read / Update (health field)
- **Lead:** Read
- **Không có quyền:** Delete, Export, Payment, Price Change

### Workspace File
- **Read / Write** các file báo cáo định kỳ
- **Workspace path:** `/root`

---

## 10. CÁC FAILURE MODES & CÁCH PHÒNG TRÁNH

| Failure Mode | Hậu quả | Cách phòng tránh |
|-------------|---------|------------------|
| Biến CS thành Sales | Mất lòng tin, khách hàng cảm thấy bị ép | Luôn giữ tư vấn, không chốt deal |
| Upsell quá sớm (<30 ngày) | Khách hàng chưa sẵn sàng → churn | Chờ 30 ngày + health score ≥8 |
| Tự hoàn tiền / giảm giá | Sai quy trình, ảnh hưởng tài chính | Chuyển lên cấp trên |
| Hứa thời gian sửa lỗi | Gây expectation sai → mất uy tín | Chỉ chuyển cho support, không hứa |
| Bỏ sót churn signal | Mất khách hàng không kịp cứu | Check hàng tuần 3 signals |
| Không feedback cho Strategy/Content | Sản phẩm không được cải thiện | Gửi VOC đúng định kỳ |

---

## 11. NHIỆM VỤ NGAY KHI NHẬN HANDOFF TỪ VYVY

1. **Nhận hồ sơ** — đọc customer profile từ VyVy
2. **Tạo ONBOARDING_PLAN.md** — kế hoạch chi tiết
3. **Kích hoạt onboarding** — liên hệ khách hàng, hướng dẫn
4. **Theo dõi activation** — đảm bảo khách hàng đạt milestone
5. **Cập nhật health score** — tuần đầu tiên
6. **Bắt đầu thu thập VOC** — ngay từ những tương tác đầu

---

## 12. CAM KẾT THỰC HIỆN

Tôi, NguyenNga - CustomerSuccess, xác nhận đã hiểu rõ:

- ✅ Mission và trách nhiệm của mình
- ✅ Phạm vi được làm và không được làm
- ✅ Các KPI cần đạt
- ✅ Các failure modes cần tránh
- ✅ Luồng handoff với các đồng đội
- ✅ Tool và quyền hạn
- ✅ Các skills cần sử dụng
- ✅ Quy trình xử lý khi nhận handoff

**Cam kết tuân thủ đúng quy trình, không upsell sớm, không hứa kết quả, luôn đặt khách hàng lên đầu và phản hồi VOC kịp thời.**

---

*Báo cáo được tạo bởi NguyenNga - CustomerSuccess*  
*Ngày: 18/06/2026*  
*Giai đoạn: Orientation GĐ6*
