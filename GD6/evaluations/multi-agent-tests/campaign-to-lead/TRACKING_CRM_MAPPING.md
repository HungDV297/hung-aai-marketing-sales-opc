# TRACKING & CRM MAPPING — Auto Trading System Setup Campaign
**Agent:** NguyenPhuoc  
**Date:** 2026-06-18  
**Source:** HANDOFF_T2N.md (từ ThaoTran) + CONTENT_PACKAGE.md + CAMPAIGN_BRIEF.md  
**Campaign:** ATS_Q3 — Auto Trading System Setup  
**Timeline:** 8 tuần (4 tuần content + 4 tuần chạy campaign)

---

## 1. Custom Fields cho Campaign Tracking

### Lead Object — Custom Fields

| Field Name | Type | Source | Map To | Description |
|------------|------|--------|--------|-------------|
| `ats_campaign` | Picklist | Hệ thống | Campaign Name | "ATS_Q3 - Auto Trading Setup" |
| `ats_lead_source` | Picklist | UTM Source | Lead Source | facebook, youtube, zalo, email, google, organic |
| `ats_lead_source_detail` | Text | UTM Content | Campaign Member | Content cụ thể (post_1_pain, video_2_explain...) |
| `ats_lead_source_medium` | Picklist | UTM Medium | Lead Source | social, broadcast, email, cpc, lead_magnet |
| `ats_campaign_stage` | Picklist | utm_campaign | Campaign Member | awareness, solution, proof, close |
| `ats_engagement_score` | Number (0-100) | Tính toán | Lead Score | Dựa trên interactions (xem Lead Scoring bên dưới) |
| `ats_lead_magnet_downloaded` | Checkbox | Landing Page | Lead | Đã tải "5 Sai Lầm" PDF? |
| `ats_webinar_registered` | Checkbox | Webinar System | Lead | Đã đăng ký webinar? |
| `ats_webinar_attended` | Checkbox | Webinar System | Lead | Đã tham dự webinar? |
| `ats_consult_booked` | Checkbox | Calendly/Booking | Lead | Đã book tư vấn 1:1? |
| `ats_consult_completed` | Checkbox | CRM | Lead | Đã hoàn thành tư vấn? |
| `ats_risk_profile` | Picklist | Consult Form | Lead | conservative, balanced, aggressive |
| `ats_investment_amount` | Currency | Consult Form | Lead | Số vốn dự kiến (VNĐ) |
| `ats_utm_source_raw` | Text | UTM Params | Campaign Member | Raw UTM value |
| `ats_utm_campaign_raw` | Text | UTM Params | Campaign Member | Raw UTM campaign |
| `ats_utm_content_raw` | Text | UTM Params | Campaign Member | Raw UTM content |
| `ats_customer_type` | Picklist | Scoring | Account | basic, pro, enterprise |
| `ats_notes` | Long Text | Manual | Lead | Ghi chú tư vấn viên |
| `ats_last_contacted` | DateTime | Auto | Lead | Lần cuối chạm |

---

## 2. UTM Field Mapping

### UTM → CRM Field Mapping

| UTM Parameter | Mapping Target | Logic |
|---------------|----------------|-------|
| `utm_source=facebook` | `ats_lead_source` | Facebook |
| `utm_source=youtube` | `ats_lead_source` | YouTube |
| `utm_source=zalo` | `ats_lead_source` | Zalo |
| `utm_source=email` | `ats_lead_source` | Email |
| `utm_source=google` | `ats_lead_source` | Google Ads |
| `utm_medium=social` | `ats_lead_source_medium` | Social Media |
| `utm_medium=broadcast` | `ats_lead_source_medium` | Broadcast |
| `utm_medium=email` | `ats_lead_source_medium` | Email |
| `utm_medium=cpc` | `ats_lead_source_medium` | Paid Search |
| `utm_medium=lead_magnet` | `ats_lead_source_medium` | Lead Magnet |
| `utm_campaign=ats_*` | `ats_campaign_stage` | Parse {stage} từ campaign name |
| `utm_content=*` | `ats_lead_source_detail` | Raw content identifier |
| `utm_source + utm_medium` | `ats_lead_source` (combined) | Tạo lead source tổng hợp |

### Example Mapping

```
URL: https://example.com/lp?utm_source=facebook&utm_medium=social&utm_campaign=ats_solution_w2&utm_content=post_4_whatis

→ ats_lead_source = "Facebook"
→ ats_lead_source_medium = "Social Media"
→ ats_campaign_stage = "solution"
→ ats_lead_source_detail = "post_4_whatis"
→ Campaign = "ATS_Q3 - Auto Trading Setup"
```

### Google Ads Specific

| Parameter | Mapping |
|-----------|---------|
| `utm_term` | Keyword từ khóa |
| `gclid` | Google Click ID (auto-convert trong CRM) |
| `utm_campaign=ats_google_{match_type}` | Match type: broad, phrase, exact |

---

## 3. Lead Source Attribution

### Attribution Model: Multi-Touch (40/40/20)

```
First Touch (40%)          Middle Touch (20%)          Last Touch (40%)
     │                            │                           │
     ▼                            ▼                           ▼
[Ad/Landing Page] → [Lead Magnet] → [Webinar] → [Consult] → [Checkout]
     │                            │                           │
  Source A                   Source B                    Source C
```

### Lead Source Weight Table

| Touchpoint | Weight | Notes |
|------------|--------|-------|
| **First Touch** | 40% | Nguồn đầu tiên lead biết đến campaign |
| **Middle Touches** | 20% | Các điểm chạm giữa (lead magnet, webinar) |
| **Last Touch** | 40% | Nguồn cuối trước khi convert (consult call) |

### Lead Score Calculation

| Action | Score | Cumulative Stage |
|--------|-------|------------------|
| Page View | 5 | Unknown |
| Lead Magnet Download | 10 | Cold |
| Email Open (any) | 15 | Cold |
| Email Click | 20 | Cold |
| Webinar Registration | 30 | Warm |
| Webinar Attended | 50 | Engaged |
| Facebook Comment/Share | 15 (bonus) | Warm |
| YouTube Subscribe | 10 (bonus) | Cold |
| Consult Call Booked | 70 | Hot |
| Consult Call Completed | 85 | Qualified |
| Trial Started (30-day) | 90 | Trial |
| Purchase Completed | 100 | Customer |
| Inactive > 30 days | -10 (penalty) | — |

**Thresholds:**
- 0-20: Cold → Email nurture
- 21-50: Warm → Webinar invite
- 51-70: Engaged → Consult call targeting
- 71-85: Hot → Sales team priority
- 86-100: Customer → Retention campaign

### Channel Source Hierarchy

```
Priority khi multiple sources:
1. Google Ads (paid intent cao nhất)
2. Facebook Ads (paid)
3. YouTube Organic (nội dung dài)
4. Facebook Organic
5. Zalo OA (broadcast)
6. Email (inbound)
7. Direct / Referral
```

---

## 4. Pipeline Stage Mapping

### Sales Pipeline: Auto Trading System Setup

| Stage | Name | Criteria | Actions | Duration |
|-------|------|----------|---------|----------|
| **1. New Lead** | Mới | Lead magnet downloaded | Gửi email seq + tag nguồn | 0-3 ngày |
| **2. Webinar Invited** | Đã Mời Webinar | Score > 20 | Invite webinar + reminder | 3-7 ngày |
| **3. Webinar Attended** | Đã Xem Webinar | Attended webinar | Gửi recording + book consult | 1-3 ngày |
| **4. Consult Scheduled** | Hẹn Tư Vấn | Consult booked | Confirm + pre-qualify | 1-2 ngày |
| **5. Consult Done** | Đã Tư Vấn | Consult completed | Gửi proposal + pricing | 1-3 ngày |
| **6. Negotiation** | Đàm Phán | Proposal sent | Follow-up + objection handling | 3-7 ngày |
| **7. Closed Won** | Thành Công | Payment received | Onboarding + setup | 48h |
| **8. Closed Lost** | Không Thành Công | Rejected/no response | Tag reason + nurture | — |

### Pipeline Rules

```
Stages 1→2: Auto (score trigger)
Stages 2→3: Manual (webinar attendance check)
Stages 3→4: Manual (SDR books consult)
Stages 4→5: Auto (Calendly webhook)
Stages 5→6: Manual (proposal sent)
Stages 6→7: Auto (payment webhook)
Stages 6→8: Manual (after 14 days no response)
```

### Stage Probability & Value

| Stage | Win Probability | Expected Deal Value |
|-------|----------------|---------------------|
| New Lead | 1% | 229,000 VNĐ |
| Webinar Invited | 3% | 687,000 VNĐ |
| Webinar Attended | 8% | 1,832,000 VNĐ |
| Consult Scheduled | 15% | 3,435,000 VNĐ |
| Consult Done | 30% | 6,870,000 VNĐ |
| Negotiation | 60% | 13,740,000 VNĐ |
| Closed Won | 100% | 22,900,000 VNĐ |

### Campaign KPI Reconciliation

| KPI from Brief | Tracking Field | Source |
|----------------|---------------|--------|
| 1,000 Lead Magnet Downloads | Count of `ats_lead_magnet_downloaded=true` | LP + CRM |
| 200 Webinar Registrations | Count of `ats_webinar_registered=true` | Webinar System |
| 100 Webinar Attendance | Count of `ats_webinar_attended=true` | Webinar System |
| 40 Consult Calls | Count of `ats_consult_completed=true` | CRM |
| 15 Sales | Count of Stage=Closed Won | CRM |
| Revenue ~345M | Sum of `ats_investment_amount` (Closed Won) | CRM |
| ROAS 2.87x | Revenue / Ad Spend | Ads Manager + CRM |
| CPA 8M | Ad Spend / Closed Won | Ads Manager + CRM |

---

## 5. Integration & Data Flow

```
[Facebook Ads] ───UTM──→ [Landing Page] ──Webhook──→ [CRM]
[Google Ads]  ───UTM──→ [Landing Page] ──Webhook──→ [CRM]
[YouTube]     ───UTM──→ [Landing Page] ──Webhook──→ [CRM]
[Zalo OA]     ────Link──→ [Landing Page] ──Webhook──→ [CRM]
[Email]       ───UTM──→ [Landing Page] ──Webhook──→ [CRM]
                                    │
                                    ▼
                              [Dashboard]
                         (Real-time KPI tracking)
```

### Required Integrations
1. **CRM** (HubSpot / Salesforce / Zoho) — Lead management
2. **Landing Page** (Google Tag Manager + UTM capture)
3. **Email Marketing** — Email sequence automation
4. **Webinar Platform** — Registration + attendance
5. **Calendly** — Consult booking
6. **Facebook Pixel** — Conversion tracking
7. **Google Analytics** — Traffic analysis
8. **Google Ads Conversion** — Paid tracking

---

## 6. Verification & Testing Checklist

| Check | Method | Owner |
|-------|--------|-------|
| UTM params generate correctly | Test URLs in Tag Manager | NguyenPhuoc |
| LP → CRM data flow | Test lead submission | Developer |
| Pipeline auto-move triggers | Test scoring rules | CRM Admin |
| Email sequence fires correctly | Test with test lead | ThaoTran |
| Webinar → CRM sync | Test registration | Developer |
| Consult booking → CRM update | Test Calendly webhook | Developer |
| Dashboard KPI matches CRM | Data reconciliation | NguyenPhuoc |
| UTM source = CRM field correctly | End-to-end test | QA |

---

## 7. Change Log

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-06-18 | NguyenPhuoc | Initial tracking & CRM mapping |

---

*Prepared by: NguyenPhuoc*
*Based on handoff from ThaoTran (HANDOFF_T2N.md) and campaign brief by AlexHormozi (CAMPAIGN_BRIEF.md)*
