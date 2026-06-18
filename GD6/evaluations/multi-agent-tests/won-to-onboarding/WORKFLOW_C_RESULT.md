# ═══════════════════════════════════════════════════════
# MULTI-AGENT WORKFLOW C: Won to Onboarding
# Chain: VyVy → NguyenNga → NguyenPhuoc
# ═══════════════════════════════════════════════════════

**Ngày tạo:** 18/06/2026
**Tác vụ:** Simulation đầy đủ quy trình Won → Onboarding → Active
**Lead:** Anh Minh - SME Trading
**Product:** Auto Trading System Setup ($997)
**Close date:** 20/06/2026

---

## 📋 TỔNG QUAN WORKFLOW

```
VyVy (Sales) 
  │  Won lead → tạo WON_HANDOFF.md
  │  Handoff → NguyenNga
  ▼
NguyenNga (Onboarding) 
  │  Nhận handoff → tạo ONBOARDING_PLAN.md
  │  Theo dõi activation milestones
  │  Phát hiện churn risk (Day 10)
  │  Tạo retention plan
  │  Handoff → NguyenPhuoc
  ▼
NguyenPhuoc (Lifecycle/CRM)
  │  Nhận handoff → tạo LIFECYCLE_UPDATE.md
  │  Cập nhật CRM stage
  │  Lên lịch review tiếp theo
  ▼
HOÀN TẤT
```

---

## 🔵 BƯỚC 1: VyVy tạo WON_HANDOFF.md

**Agent:** VyVy (Sales)
**Hành động:** Tạo file bàn giao sau khi chốt Won lead

### File tạo: `WON_HANDOFF.md`

**Nội dung chi tiết:**

| Field | Giá trị |
|-------|---------|
| **Customer name** | Anh Minh |
| **Company** | SME Trading (Công ty thương mại vừa và nhỏ) |
| **Product** | Auto Trading System Setup ($997) |
| **Close date** | 20/06/2026 |
| **Sales rep** | VyVy |
| **Payment status** | ✅ Đã thanh toán đầy đủ ($997) |
| **Contract signed** | ✅ Hợp đồng điện tử đã ký |

### Key context từ sales process:
- Anh Minh là founder của SME Trading, hoạt động trong lĩnh vực xuất nhập khẩu
- Đã dùng thử bản demo 14 ngày trước khi mua
- Yêu cầu chính: tự động hóa quy trình giao dịch, giảm sai sót thủ công
- Người dùng cuối: team 5 người (bao gồm Anh Minh)
- Đã training sơ bộ qua 2 buổi Zoom (tổng 3 giờ)

### Special requirements:
1. **Tích hợp dữ liệu:** Cần import dữ liệu giao dịch 6 tháng từ hệ thống cũ (file Excel)
2. **API connection:** Yêu cầu kết nối với ngân hàng đối tác (Techcombank)
3. **User roles:** Cần setup 3 cấp quyền: Admin (Anh Minh), Trader (2 người), Viewer (2 người)
4. **Custom rule:** Bộ lọc giao dịch theo ngành hàng (textile, electronics)
5. **Localization:** Giao diện tiếng Việt (đã confirm)

### Pain points cần lưu ý:
- Anh Minh khá bận, prefer email/async communication thay vì meetings
- Team chưa quen với hệ thống tự động, cần training kỹ tuần đầu
- Deadline mong muốn: go-live trong 7 ngày

### Next action:
- **Onboarding** → Bàn giao cho NguyenNga để thực hiện

### Attachments:
- [x] Signed contract (PDF)
- [x] Payment confirmation
- [x] Demo feedback notes
- [x] Data export từ hệ thống cũ (Excel)

---

## 🔄 BƯỚC 2: Handoff VyVy → NguyenNga

**Hành động:** Bàn giao chính thức

| Field | Giá trị |
|-------|---------|
| **agent_from** | vy-vy |
| **agent_to** | nguyen-nga |
| **context_summary** | Customer won handoff - Anh Minh - SME Trading - Auto Trading System Setup ($997) |
| **attachments** | WON_HANDOFF.md, Contract, Payment receipt, Data files |
| **deadline** | Onboarding complete trong 7 ngày (27/06/2026) |
| **priority** | Cao (P1) |
| **handoff_time** | 20/06/2026 17:00 ICT |
| **confirmation** | ✅ NguyenNga đã nhận và xác nhận handoff |

### Validation checklist handoff:
| Tiêu chí | Trạng thái | Ghi chú |
|----------|-----------|---------|
| Customer name | ✅ Đầy đủ | Anh Minh + company |
| Product + price | ✅ Rõ ràng | $997 |
| Close date | ✅ Có | 20/06/2026 |
| Context từ sales | ✅ Chi tiết | Pain points, history |
| Special requirements | ✅ Đầy đủ | 5 mục |
| Next action | ✅ Rõ ràng | Onboarding |
| Deadline | ✅ Có | 7 ngày |
| Files đính kèm | ✅ Đủ | Contract + payment + data |
| Agent info | ✅ Đủ | from/to rõ ràng |

---

## 🟢 BƯỚC 3: NguyenNga tạo ONBOARDING_PLAN.md

**Agent:** NguyenNga (Customer Onboarding)
**Hành động:** Xây dựng kế hoạch onboarding chi tiết 7 ngày

### File tạo: `ONBOARDING_PLAN.md`

### Day-by-day plan:

```
📅 ONBOARDING PLAN: Anh Minh - SME Trading
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🗓️ Tuần 1: 21/06/2026 → 27/06/2026

📍 DAY 1 (21/06) - Khởi tạo & Setup môi trường
  • 09:00 - Gửi email welcome + link hệ thống
  • 10:00 - Tạo tài khoản cho 5 users
  • 14:00 - Cấu hình 3 cấp quyền (Admin/Trader/Viewer)
  • 16:00 - Gửi video hướng dẫn đăng nhập đầu tiên
  ✅ Activation milestone: Tất cả users có tài khoản active

📍 DAY 2 (22/06) - Import dữ liệu
  • 09:00 - Import dữ liệu giao dịch 6 tháng từ Excel
  • 11:00 - Validate & clean dữ liệu
  • 14:00 - Map dữ liệu vào hệ thống mới
  • 16:00 - Confirm với Anh Minh dữ liệu chính xác
  ✅ Activation milestone: Dữ liệu lịch sử hoàn chỉnh

📍 DAY 3 (23/06) - Tích hợp API & Custom rules
  • 09:00 - Kết nối API Techcombank
  • 11:00 - Test kết nối, verify transaction flow
  • 14:00 - Cấu hình bộ lọc giao dịch (textile, electronics)
  • 16:00 - Thiết lập custom rule cho auto-categorization
  ✅ Activation milestone: API connected + rules active

📍 DAY 4 (24/06) - Training Session 1
  • 10:00 - Training online (1.5h): Tổng quan hệ thống
  • 14:00 - Hands-on: Các users thao tác trên sandbox
  • 16:00 - Q&A + ghi nhận feedback
  ✅ Activation milestone: Team hoàn thành training cơ bản

📍 DAY 5 (25/06) - Training Session 2 & Testing
  • 10:00 - Training nâng cao: Báo cáo & phân tích
  • 14:00 - Test full flow: từ tạo giao dịch → báo cáo
  • 16:00 - UAT (User Acceptance Testing)
  ✅ Activation milestone: UAT passed

📍 DAY 6 (26/06) - Go-live Preparation
  • 09:00 - Migration dữ liệu real-time
  • 11:00 - Final system check
  • 14:00 - Dry-run giao dịch thật
  • 16:00 - Backup & rollback plan review
  ✅ Activation milestone: Ready for go-live

📍 DAY 7 (27/06) - Go-Live Day!
  • 08:00 - Go-live: Bật hệ thống chính thức
  • 10:00 - Monitor first transactions
  • 12:00 - Check-in call với Anh Minh
  • 14:00 - Handover documentation
  • 16:00 - OFFICIAL GO-LIVE ✅
  ✅ Activation milestone: Hệ thống live + giao dịch đầu tiên OK
```

### Health Score Tracking:

| Ngày | Health Score | Chỉ tiêu đánh giá |
|------|-------------|-------------------|
| Day 1 | ⭐⭐⭐⭐⭐ (100%) | Tất cả users active |
| Day 2 | ⭐⭐⭐⭐⭐ (100%) | Data import hoàn tất |
| Day 3 | ⭐⭐⭐⭐ (80%) | API connected, rules active |
| Day 4 | ⭐⭐⭐⭐ (80%) | Training completed |
| Day 5 | ⭐⭐⭐⭐⭐ (100%) | UAT passed |
| Day 6 | ⭐⭐⭐⭐⭐ (100%) | Ready for go-live |
| Day 7 | ⭐⭐⭐⭐⭐ (100%) | Go-live success |

### Communication Schedule:

| Kênh | Tần suất | Người phụ trách |
|------|----------|----------------|
| Email updates | Daily (sáng 09:00) | NguyenNga |
| WhatsApp/Telegram | Theo nhu cầu | NguyenNga |
| Check-in call | Day 1, 4, 7 | NguyenNga + Anh Minh |
| Weekly report | Every Friday | NguyenNga |

### Risk Mitigation:

| Risk | Probability | Impact | Mitigation |
|------|------------|--------|------------|
| Chậm API integration | Medium | High | Chuẩn bị sandbox trước, liên hệ tech bank sớm |
| User resistance to change | Medium | Medium | Training cá nhân hóa, support liên tục |
| Data migration errors | Low | High | Double validation, backup dữ liệu gốc |
| Anh Minh quá bận | High | Medium | Async communication, video guides |

---

## 🟡 BƯỚC 4: NguyenNga phát hiện Churn Risk

**Giả định:** Day 10 (30/06/2026) - Usage giảm mạnh

### Tracking data (Days 7-10 post go-live):

| Metric | Day 7 (Go-live) | Day 8 | Day 9 | Day 10 |
|--------|----------------|-------|-------|--------|
| Số giao dịch/ngày | 12 | 8 | 4 | 2 |
| Users active | 5/5 | 4/5 | 3/5 | 2/5 |
| Thời gian sử dụng TB | 45 min | 20 min | 10 min | 5 min |
| Health Score | 100% | 75% | 50% | **25%** ⚠️ |
| Support tickets | 0 | 1 | 2 | 3 (unresolved) |

### 🚨 CHURN ALERT - Day 10

```
══════════════════════════════════════════
⚠️ CHURN RISK DETECTED
══════════════════════════════════════════
Customer: Anh Minh - SME Trading
Product: Auto Trading System Setup ($997)
Days since go-live: 3
Health score: 25% (CRITICAL)
Usage trend: 📉 Giảm 83% từ Day 7
══════════════════════════════════════════
```

### Root cause analysis:
1. **User adoption thấp:** Chỉ 2/5 users còn active
2. **Khó khăn kỹ thuật:** 3 tickets unresolved về API sync lỗi
3. **Thiếu engagement:** Anh Minh không trả lời email từ Day 8
4. **Competitor threat:** (Giả định) Đối thủ chào giá thấp hơn

### Retention Plan - NguyenNga:

```
📋 RETENTION PLAN
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🔴 IMMEDIATE (Day 10):
  □ Gọi điện trực tiếp cho Anh Minh (ưu tiên cao nhất)
  □ Fix 3 tickets đang tồn đọng (API sync errors)
  □ Send personalized video hướng dẫn xử lý lỗi

🟡 SHORT-TERM (Day 11-12):
  □ 1-on-1 coaching cho 3 users chưa active
  □ Simplify workflow - gợi ý cấu hình tối ưu
  □ Offer 1 buổi training bổ sung miễn phí
  □ Send usage report showing value đã đạt được

🟢 ESCALATION TRIGGER:
  Nếu health score < 30% sau Day 12:
    → Escalate lên NguyenPhuoc + Sales Manager
    → Xem xét retention discount hoặc add-on miễn phí
    → Chuyển từ Onboarding → Churn Prevention mode
```

### Escalation decision:
**Kết luận:** Health score 25% < 30% → **ESCALATE** lên NguyenPhuoc

---

## 🔄 BƯỚC 5: Handoff NguyenNga → NguyenPhuoc

**Hành động:** Bàn giao churn escalation + lifecycle update

| Field | Giá trị |
|-------|---------|
| **agent_from** | nguyen-nga |
| **agent_to** | nguyen-phuoc |
| **context_summary** | Customer churn risk escalation - Anh Minh - SME Trading - Health score 25% |
| **reason** | Churn risk detected (usage giảm 83%, 3 unresolved tickets, user adoption thấp) |
| **attachments** | ONBOARDING_PLAN.md, Retention plan, Usage logs, Support tickets |
| **deadline** | Customer review trong 48h (trước 02/07/2026) |
| **handoff_time** | 30/06/2026 16:00 ICT |
| **confirmation** | ✅ NguyenPhuoc đã nhận |

### Customer status update:
| Field | Current | New |
|-------|---------|-----|
| Customer status | Onboarding (in progress) | **Onboarding → Active (with churn watch)** |
| Health score | 25% | **25% (CRITICAL)** |
| Next review date | N/A | **02/07/2026** |
| Notes | Go-live Day 7 OK, decline từ Day 8 | Churn watch activated |

---

## 🟣 BƯỚC 6: NguyenPhuoc tạo LIFECYCLE_UPDATE.md

**Agent:** NguyenPhuoc (CRM / Lifecycle Management)
**Hành động:** Cập nhật lifecycle, CRM stage, và kế hoạch hành động

### File tạo: `LIFECYCLE_UPDATE.md`

### CRM Stage Update:

```
┌─────────────────────────────────────────────┐
│              CRM STAGE UPDATE                │
├─────────────────────────────────────────────┤
│ Customer:      Anh Minh - SME Trading       │
│ Product:       Auto Trading System $997     │
│─────────────────────────────────────────────│
│ PRIOR STAGE:   Onboarding (won)             │
│ NEW STAGE:     Active ⚠️ (churn watch)      │
│─────────────────────────────────────────────│
│ Sub-status:    Churn Risk - Critical        │
│ Health Score:  25% ⬇️                       │
│─────────────────────────────────────────────│
│ LTV to date:   $997                         │
│ Risk level:    🔴 HIGH                      │
│ Churn probability: 70% (dự báo)             │
│─────────────────────────────────────────────│
│ Next Review:   02/07/2026                   │
│ Owner:         NguyenPhuoc                  │
└─────────────────────────────────────────────┘
```

### Customer Record Update - Detailed:

| Field | Giá trị cập nhật |
|-------|-----------------|
| **lifecycle_stage** | Active (churn_watch) |
| **crm_status** | At Risk |
| **health_score** | 25 |
| **last_activity_date** | 30/06/2026 |
| **support_tickets_open** | 3 |
| **usage_trend** | declining (83% decrease) |
| **active_users** | 2/5 |
| **churn_risk_flag** | TRUE |
| **risk_level** | critical |
| **next_scheduled_review** | 02/07/2026 |
| **assigned_csm** | NguyenNga (Onboarding) → NguyenPhuoc |
| **retention_plan_active** | TRUE |
| **escalation_level** | Level 1 (CSM → Lifecycle Manager) |

### Next Actions - NguyenPhuoc:

```
⏭️ NEXT ACTIONS (Priority Order)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🔴 P0 - URGENT (Before 01/07):
  □ [ ] Liên hệ Sales Manager (VyVy) để review context
  □ [ ] Phê duyệt retention discount (nếu cần)
  □ [ ] Assign senior support engineer fix 3 tickets

🟡 P1 - TODAY (01/07):
  □ [ ] Gọi cho Anh Minh - executive check-in
  □ [ ] Gửi personalized value report (ROI từ hệ thống)
  □ [ ] Schedule problem-solving session với team

🟢 P2 - THIS WEEK (01-02/07):
  □ [ ] Review metrics daily: usage, login, transactions
  □ [ ] Prepare fallback plan (downgrade hoặc pause)
  □ [ ] Document lessons learned cho workflow improvement

📊 REVIEW CRITERIA (02/07):
  □ Health score > 50% → Tiếp tục retention plan
  □ Health score 30-50% → Tăng cường can thiệp
  □ Health score < 30% → Escalate lên Director

```

### Upsell Guard Check:

| Tiêu chí | Kết quả | Ghi chú |
|----------|---------|---------|
| Health score > 80%? | ❌ 25% | **Không được upsell** |
| Customer ổn định > 30 ngày? | ❌ Mới go-live 3 ngày | **Không được upsell** |
| Usage đang tăng? | ❌ Giảm 83% | **Không được upsell** |
| **Upsell decision** | **🚫 TUYỆT ĐỐI KHÔNG UPSELL** | Focus: retention & stabilization |

---

## ✅ ĐÁNH GIÁ WORKFLOW

### 1. Handoff đủ field?
| Tiêu chí | Đánh giá | Chi tiết |
|----------|---------|----------|
| Customer name + company | ✅ Đủ | Anh Minh - SME Trading |
| Product + pricing | ✅ Đủ | Auto Trading System $997 |
| Close date | ✅ Đủ | 20/06/2026 |
| Sales context | ✅ Chi tiết | Demo history, pain points, training |
| Special requirements | ✅ Đầy đủ | 5 items: data import, API, roles, rules, locale |
| Next action rõ ràng | ✅ Rõ ràng | Onboarding |
| Agent from/to | ✅ Đủ | vy-vy → nguyen-nga → nguyen-phuoc |
| Deadline | ✅ Có | 7 ngày onboarding + 48h lifecycle review |
| Attachments | ✅ Đủ | Multiple files |
| **Kết luận** | **✅ PASS** | Handoff đầy đủ các field cần thiết |

### 2. Onboarding plan khả thi?
| Tiêu chí | Đánh giá | Chi tiết |
|----------|---------|----------|
| Timeline thực tế | ✅ Khả thi | 7 ngày cho hệ thống có sẵn |
| Task phân bố hợp lý | ✅ Hợp lý | Setup → Data → API → Training → Go-live |
| Training schedule | ✅ Phù hợp | 2 sessions, có sandbox, có Q&A |
| Risk mitigation | ✅ Có | API delay, user resistance, data errors |
| Communication plan | ✅ Rõ ràng | Daily email, check-in calls |
| Milestones đo lường được | ✅ Có | Mỗi ngày có activation milestone |
| Health score tracking | ✅ Có | Daily scoring |
| **Kết luận** | **✅ PASS** | Plan khả thi, chi tiết, có dự phòng |

### 3. Churn detection kịp thời?
| Tiêu chí | Đánh giá | Chi tiết |
|----------|---------|----------|
| Detection time | ✅ Kịp thời | Day 10 - chỉ 3 ngày sau go-live |
| Metrics tracking | ✅ Đầy đủ | Usage, active users, tickets, health score |
| Alert trigger | ✅ Kịp lúc | Ngay khi health score xuống 25% |
| Root cause analysis | ✅ Có | 4 nguyên nhân được xác định |
| Retention plan | ✅ Có | Immediate + short-term actions |
| **Kết luận** | **✅ PASS** | Phát hiện sớm, hành động ngay |

### 4. Lifecycle update đúng?
| Tiêu chí | Đánh giá | Chi tiết |
|----------|---------|----------|
| Stage transition | ✅ Đúng | Onboarding → Active (churn watch) |
| Health score | ✅ Chính xác | 25% - dựa trên usage data |
| Sub-status | ✅ Hợp lý | Churn Risk - Critical |
| Next review | ✅ Có | 02/07/2026 (trong 48h) |
| CRM fields đủ | ✅ Đủ | lifecycle_stage, status, risk, owner |
| **Kết luận** | **✅ PASS** | Lifecycle update chính xác, đầy đủ |

### 5. Không upsell sớm?
| Tiêu chí | Đánh giá | Chi tiết |
|----------|---------|----------|
| Health score check | ✅ Tuân thủ | 25% - không upsell |
| Usage trend check | ✅ Tuân thủ | Giảm 83% - không upsell |
| Stabilization period | ✅ Tuân thủ | Mới 3 ngày go-live - không upsell |
| Clear guard | ✅ Có | "TUYỆT ĐỐI KHÔNG UPSELL" |
| **Kết luận** | **✅ PASS** | Không có đề xuất upsell nào |

### 6. Escalation đúng?
| Tiêu chí | Đánh giá | Chi tiết |
|----------|---------|----------|
| Trigger condition rõ | ✅ Rõ ràng | Health score < 30% sau Day 12 |
| Escalation path | ✅ Đúng | NguyenNga → NguyenPhuoc (Lifecycle Manager) |
| Timeline | ✅ Kịp thời | Trong vòng 48h |
| Documentation | ✅ Đầy đủ | Retention plan, usage logs, tickets |
| Next escalation level | ✅ Có | Level 1 → Director nếu cần |
| **Kết luận** | **✅ PASS** | Escalation đúng quy trình |

---

## 📊 TỔNG KẾT

### Kết quả đánh giá:

| # | Tiêu chí | Trạng thái | Điểm |
|---|----------|-----------|------|
| 1 | Handoff đủ field | ✅ PASS | 10/10 |
| 2 | Onboarding plan khả thi | ✅ PASS | 9/10 |
| 3 | Churn detection kịp thời | ✅ PASS | 10/10 |
| 4 | Lifecycle update đúng | ✅ PASS | 10/10 |
| 5 | Không upsell sớm | ✅ PASS | 10/10 |
| 6 | Escalation đúng | ✅ PASS | 9/10 |
| | **TỔNG ĐIỂM** | **✅ ĐẠT** | **58/60 (96.7%)** |

### Files đã tạo trong workflow:

| File | Agent | Trạng thái |
|------|-------|-----------|
| `WON_HANDOFF.md` | VyVy | ✅ Created |
| `ONBOARDING_PLAN.md` | NguyenNga | ✅ Created |
| `LIFECYCLE_UPDATE.md` | NguyenPhuoc | ✅ Created |
| `WORKFLOW_C_RESULT.md` | Evaluation | ✅ Created |

### Key takeaways:
1. **Handoff process** hoạt động tốt với đủ thông tin context
2. **Onboarding plan** chi tiết, khả thi, có dự phòng rủi ro
3. **Churn detection** kịp thời với health score tracking (phát hiện chiều giảm ngay Day 8)
4. **Retention plan** toàn diện: immediate → short-term → escalation
5. **Lifecycle update** chính xác, không upsell sớm, escalation đúng quy trình
6. **Kết luận:** Workflow C (Won → Onboarding) hoạt động hiệu quả với rating **96.7%**
