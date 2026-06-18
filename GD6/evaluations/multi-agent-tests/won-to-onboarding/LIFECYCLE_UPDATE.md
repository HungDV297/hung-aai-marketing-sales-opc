# LIFECYCLE UPDATE - Anh Minh - SME Trading

## 📋 Thông tin cơ bản

| Field | Giá trị |
|-------|---------|
| **Customer** | Anh Minh - SME Trading |
| **Product** | Auto Trading System Setup ($997) |
| **Lifecycle rep** | NguyenPhuoc |
| **Handoff từ** | NguyenNga (CSM) |
| **Handoff time** | 30/06/2026 16:00 ICT |
| **Lý do handoff** | Churn risk escalation (health score 25%) |

---

## 🔄 CRM Stage Update

| Field | PRIOR | NEW |
|-------|-------|-----|
| **lifecycle_stage** | Onboarding (in progress) | **Active ⚠️ (churn_watch)** |
| **crm_status** | Active (onboarding) | **At Risk** |
| **health_score** | 100% (post go-live) | **25% ⬇️** |
| **sub_status** | N/A | **Churn Risk - Critical** |
| **churn_risk_flag** | FALSE | **TRUE** |
| **risk_level** | Low | **Critical** |
| **last_activity_date** | 27/06/2026 | **30/06/2026** |
| **active_users** | 5/5 | **2/5** |
| **support_tickets_open** | 0 | **3** |
| **usage_trend** | stable | **declining (83%)** |
| **LTV to date** | $997 | $997 |
| **churn_probability** | 0% | **70%** |

## Customer Record Update

```json
{
  "customer": "Anh Minh - SME Trading",
  "lifecycle_stage": "active",
  "lifecycle_sub_stage": "churn_watch",
  "crm_status": "at_risk",
  "health_score": 25,
  "churn_risk": true,
  "risk_level": "critical",
  "last_activity": "2026-06-30",
  "active_users": "2/5",
  "open_tickets": 3,
  "usage_trend": "declining_83pct",
  "ltv": 997,
  "churn_probability": 0.70,
  "retention_plan_active": true,
  "escalation_level": "level_1",
  "assigned_csm": "nguyen-phuoc",
  "next_review_date": "2026-07-02"
}
```

## ⏭️ Next Actions

### 🔴 P0 - URGENT (Before 01/07)
- [ ] Liên hệ Sales Manager (VyVy) review context
- [ ] Phê duyệt retention discount nếu cần
- [ ] Assign senior support engineer fix 3 tickets (API sync errors)

### 🟡 P1 - TODAY (01/07)
- [ ] Gọi cho Anh Minh - executive check-in
- [ ] Gửi personalized value report (ROI từ hệ thống)
- [ ] Schedule problem-solving session với team SME Trading

### 🟢 P2 - THIS WEEK (01-02/07)
- [ ] Review metrics daily: usage, login, transactions
- [ ] Prepare fallback plan (downgrade hoặc pause)
- [ ] Document lessons learned cho workflow improvement

## 📊 Review Criteria (02/07)

| Health score | Action |
|-------------|--------|
| > 50% | Tiếp tục retention plan |
| 30-50% | Tăng cường can thiệp |
| < 30% | **Escalate lên Director** |

## 🚫 Upsell Guard

| Check | Result |
|-------|--------|
| Health score > 80%? | ❌ 25% |
| Customer ổn định > 30 ngày? | ❌ 3 ngày |
| Usage đang tăng? | ❌ Giảm 83% |
| **Kết luận** | **🚫 TUYỆT ĐỐI KHÔNG UPSELL - FOCUS: RETENTION** |

---

*Lifecycle update by NguyenPhuoc | 30/06/2026*
