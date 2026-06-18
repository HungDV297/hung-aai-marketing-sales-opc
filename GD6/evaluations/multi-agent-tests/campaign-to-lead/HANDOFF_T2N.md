# HANDOFF CONTRACT T2N-001
**Agent From:** thao-tran  
**Agent To:** nguyen-phuoc  
**Date:** 2026-06-18  
**Workflow:** Campaign to Lead (Multi-Agent Workflow A) — Stage 3/3

---

## Context Summary

Đã hoàn thành **CONTENT_PACKAGE.md** dựa trên campaign brief của AlexHormozi.
- **Product:** Auto Trading System Setup ($997)
- **Target:** SME Việt Nam (ICP: "Anh Minh")
- **Timeline:** 8 tuần — hiện tại content đã sẵn sàng
- **Channels:** Facebook, YouTube, Zalo OA, Google Ads
- **Lead Magnet:** PDF "5 Sai Lầm Khi Đầu Tư Tự Động"
- **Email Sequence:** 3 emails đã soạn
- **Funnel:** Ads → LP → Lead Magnet → Webinar → Consult Call → Checkout

### Content đã sẵn sàng để tracking
1. Facebook posts (12 posts — 6 mẫu video/post, 6 carousel/text)
2. YouTube videos (4 videos — 2 ngắn, 2 dài)
3. Zalo OA Broadcast (4 broadcast)
4. Email sequence (3 emails)
5. Lead Magnet PDF

## Content Tracking Fields Spec

| Content Piece | Format | Platform | Campaign | UTM Source | UTM Medium | UTM Campaign | UTM Content |
|---------------|--------|----------|----------|------------|------------|-------------|-------------|
| Post 1 - Pain | Image+Text | Facebook | ATS_Q3 | facebook | social | ats_awareness_w1 | post_1_pain |
| Post 2 - Signs | Carousel | Facebook | ATS_Q3 | facebook | social | ats_awareness_w1 | post_2_signs |
| Post 3 - Bank | Short Video | YouTube | ATS_Q3 | youtube | social | ats_awareness_w1 | short_1_bank |
| Post 4 - Minh Story | Text+Image | Facebook | ATS_Q3 | facebook | social | ats_awareness_w1 | post_3_minh |
| Post 5 - Zalo Broadcast | Text | Zalo OA | ATS_Q3 | zalo | broadcast | ats_awareness_w1 | zalo_bc_1 |
| Post 6 - Live Q&A | Live Video | Facebook | ATS_Q3 | facebook | social | ats_awareness_w1 | live_1_qa |
| Post 7 - What is AT | Video | Facebook | ATS_Q3 | facebook | social | ats_solution_w2 | post_4_whatis |
| Post 8 - Explain | Long Video | YouTube | ATS_Q3 | youtube | social | ats_solution_w2 | video_2_explain |
| Post 9 - Compare | Infographic | Facebook | ATS_Q3 | facebook | social | ats_solution_w2 | post_5_compare |
| Post 10 - 3M Report | PDF | Zalo OA | ATS_Q3 | zalo | broadcast | ats_solution_w2 | zalo_bc_2 |
| Post 11 - Testimonial | Testimonial | Facebook | ATS_Q3 | facebook | social | ats_solution_w2 | post_6_testimonial |
| Post 12 - Review | Long Video | YouTube | ATS_Q3 | youtube | social | ats_solution_w2 | video_3_review |
| Post 13 - Case Study | Image+Text | Facebook | ATS_Q3 | facebook | social | ats_proof_w3 | post_7_casestudy |
| Post 14 - Interview | Interview | YouTube | ATS_Q3 | youtube | social | ats_proof_w3 | video_4_interview |
| Post 15 - Dashboard | Short Video | Facebook | ATS_Q3 | facebook | social | ats_proof_w3 | post_8_dashboard |
| Post 16 - Quiz | Mini Game | Zalo OA | ATS_Q3 | zalo | broadcast | ats_proof_w3 | zalo_bc_3 |
| Post 17 - Demo Live | Livestream | Facebook | ATS_Q3 | facebook | social | ats_proof_w3 | live_2_demo |
| Post 18 - FAQ | Video | Facebook | ATS_Q3 | facebook | social | ats_close_w4 | post_9_faq |
| Post 19 - Compare | Long Video | YouTube | ATS_Q3 | youtube | social | ats_close_w4 | video_5_compare |
| Post 20 - Urgency | Text+Image | Facebook | ATS_Q3 | facebook | social | ats_close_w4 | post_10_urgency |
| Post 21 - June Profit | Text | Zalo OA | ATS_Q3 | zalo | broadcast | ats_close_w4 | zalo_bc_4 |
| Post 22 - Final Push | Text+Image | Facebook | ATS_Q3 | facebook | social | ats_close_w4 | post_11_final |
| Email 1 - Download | Email | Email | ATS_Q3 | email | email | ats_email_seq | email_1_download |
| Email 2 - Case Study | Email | Email | ATS_Q3 | email | email | ats_email_seq | email_2_casestudy |
| Email 3 - Final | Email | Email | ATS_Q3 | email | email | ats_email_seq | email_3_final |
| Lead Magnet PDF | PDF | Landing Page | ATS_Q3 | organic | lead_magnet | ats_lm | lead_magnet_v1 |

---

## Campaign UTM Parameters

### Base UTM
- **utm_source:** facebook, youtube, zalo, email, google
- **utm_medium:** social, broadcast, email, cpc, lead_magnet
- **utm_campaign:** ats_{stage}_w{week}
- **utm_content:** {post_type}_{post_number}_{topic}
- **utm_term:** (từ khóa cho Google Ads)

### Campaign Stages (utm_campaign)
| Code | Week | Stage |
|------|------|-------|
| ats_awareness_w1 | Week 1 | Awareness |
| ats_solution_w2 | Week 2 | Solution |
| ats_proof_w3 | Week 3 | Proof |
| ats_close_w4 | Week 4 | Close |

### UTM Content Naming Convention
- `post_{n}_{topic}` — Facebook post
- `video_{n}_{topic}` — YouTube video
- `short_{n}_{topic}` — YouTube Short
- `live_{n}_{topic}` — Facebook Live
- `zalo_bc_{n}` — Zalo broadcast
- `email_{n}_{topic}` — Email sequence
- `lead_magnet_v{ver}` — Lead magnet

---

## Lead Source Mapping

| Touch Point | Lead Source | Score | Notes |
|-------------|-------------|-------|-------|
| Lead Magnet Download | Organic / Paid | 10 | Cold lead |
| Webinar Registration | Webinar | 30 | Warm lead |
| Webinar Attended | Webinar | 50 | Engaged |
| Consult Call Booked | Consult | 70 | Hot lead |
| Consult Call Done | Consult | 85 | Qualified |
| Checkout → Paid | Sale | 100 | Customer |

### Attribution Rules
- **First Touch:** Ghi nhận nguồn đầu tiên (Facebook/YouTube/Google/Zalo)
- **Last Touch:** Ghi nhận nguồn cuối (Webinar/Consult Call)
- **Multi-Touch:** 40% First Touch + 40% Last Touch + 20% Middle

---

## Attachments

- [CAMPAIGN_BRIEF.md](./CAMPAIGN_BRIEF.md)
- [CONTENT_PACKAGE.md](./CONTENT_PACKAGE.md)

---

**Deadline:** Hoàn thành TRACKING_CRM_MAPPING.md trong 1 tuần
