# SKILL DEPENDENCY MAP — Phòng Marketing-Sales OPC

> GĐ3 — Bản đồ phụ thuộc giữa các Skill
> Dùng để lập thứ tự triển khai GĐ4

## Dependency Graph

```
                          ┌─────────────────────────┐
                          │   hormozi-value-equation │ ← Nền tảng cho mọi Hormozi skill
                          └────────────┬────────────┘
                                       │
              ┌────────────────────────┼────────────────────────┐
              │                        │                        │
              ▼                        ▼                        ▼
   ┌──────────────────┐    ┌──────────────────┐    ┌──────────────────────┐
   │ hormozi-offer-   │    │ hormozi-lead-    │    │ hormozi-customer-    │
   │     design       │    │    magnet        │    │    ascension         │
   └────────┬─────────┘    └────────┬─────────┘    └──────────┬───────────┘
            │                       │                         │
            ▼                       ▼                         ▼
   ┌──────────────────┐    ┌──────────────────┐    ┌──────────────────────┐
   │ hormozi-pricing  │    │ hormozi-core-    │    │   retention          │
   │                  │    │  four-leads      │    │   churn-detection    │
   └────────┬─────────┘    └────────┬─────────┘    │   renewal            │
            │                       │              └──────────────────────┘
            ▼                       ▼
   ┌──────────────────┐    ┌──────────────────┐
   │ hormozi-sales-   │    │ hormozi-growth-  │
   │   framework      │    │    metrics       │
   └──────────────────┘    └──────────────────┘

```

## Dependency Layers

### Layer 0 — Foundation (không phụ thuộc skill nào khác)

| Skill | Lý do |
|-------|-------|
| hormozi-value-equation | Nền tảng tư duy giá trị, mọi skill Hormozi khác dùng |
| market-research | Input cho mọi skill chiến lược |
| evidence-based-research | Phương pháp nghiên cứu nền |
| vietnam-market-localization | Context cho mọi skill |
| content-compliance | Cross-cutting |
| data-governance | Cross-cutting |
| ethical-selling | Cross-cutting |

### Layer 1 — Strategy (phụ thuộc Layer 0)

| Skill | Phụ thuộc |
|-------|-----------|
| competitor-intelligence | market-research |
| icp-persona-design | market-research, vietnam-market-localization |
| positioning | value-equation, market-research |
| customer-journey | icp-persona-design, value-equation |
| brand-voice | positioning, vietnam-market-localization |

### Layer 2 — Design (phụ thuộc Layer 1)

| Skill | Phụ thuộc |
|-------|-----------|
| hormozi-offer-design | value-equation, icp-persona-design, positioning |
| hormozi-lead-magnet | value-equation, icp-persona-design |
| funnel-architecture | offer-design, customer-journey |
| campaign-planning | funnel-architecture, offer-design |
| content-strategy | brand-voice, lead-magnet |

### Layer 3 — Production (phụ thuộc Layer 2)

| Skill | Phụ thuộc |
|-------|-----------|
| hormozi-core-four-leads | lead-magnet, content-strategy |
| direct-response-copywriting | content-strategy, brand-voice |
| social-content | content-strategy, brand-voice |
| short-video-scripting | content-strategy, brand-voice |
| email-content | content-strategy, direct-response-copywriting |
| lead-magnet-production | lead-magnet, content-strategy |
| content-repurposing | social-content, short-video-scripting |

### Layer 4 — Operations (phụ thuộc Layer 2+3)

| Skill | Phụ thuộc |
|-------|-----------|
| hormozi-pricing | offer-design, value-equation |
| hormozi-sales-framework | offer-design, pricing, value-equation |
| lead-qualification | icp-persona-design, lead-scoring |
| lead-scoring | crm-data-modeling, icp-persona-design |
| discovery | sales-framework, lead-qualification |
| consultative-selling | sales-framework, pricing |
| objection-handling | sales-framework, consultative-selling |
| proposal-writing | pricing, offer-design, sales-framework |
| follow-up | crm-discipline, lead-lifecycle |
| crm-discipline | espocrm-operations, pipeline-design |

### Layer 5 — Analytics (phụ thuộc Layer 2+4)

| Skill | Phụ thuộc |
|-------|-----------|
| hormozi-growth-metrics | funnel-architecture, campaign-planning |
| pipeline-design | funnel-architecture, crm-data-modeling |
| lead-lifecycle | pipeline-design, lead-scoring |
| attribution | funnel-analytics, growth-metrics |
| funnel-analytics | growth-metrics, pipeline-design |
| dashboard | funnel-analytics, attribution |
| data-hygiene | crm-data-modeling |
| workflow-specification | pipeline-design, crm-data-modeling |

### Layer 6 — Customer Success (phụ thuộc Layer 4)

| Skill | Phụ thuộc |
|-------|-----------|
| hormozi-customer-ascension | offer-design, sales-framework |
| customer-onboarding | customer-ascension, crm-discipline |
| activation | onboarding, customer-journey |
| support-triage | escalation-management |
| customer-health-scoring | growth-metrics, funnel-analytics |
| churn-detection | customer-health-scoring |
| retention | customer-ascension, churn-detection |
| renewal | retention, customer-health-scoring |
| voice-of-customer | retention, support-triage |
| customer-education | onboarding, activation |
| escalation-management | support-triage |

---

## Critical Path (đường găng triển khai)

```
value-equation → offer-design → sales-framework → lead-qualification
                 ↓                ↓
              pricing          consultative-selling
                                   ↓
                              objection-handling
                                   ↓
                              proposal-writing
                                   ↓
                              customer-ascension
                                   ↓
                              onboarding → retention → renewal
```

---

## Hormozi Skill Dependency Cluster

```
                    ┌──────────────────┐
                    │  value-equation  │ ← GỐC
                    └────────┬─────────┘
                             │
         ┌───────────────────┼───────────────────┐
         │                   │                   │
         ▼                   ▼                   ▼
   offer-design        lead-magnet       customer-ascension
         │                   │                   │
    ┌────┴────┐         ┌────┴────┐         ┌────┴────┐
    │         │         │         │         │         │
    ▼         ▼         ▼         ▼         ▼         ▼
 pricing   sales-    core-four  content-  retention  renewal
           frame-    -leads     strategy
           work
                         │
                         ▼
                   growth-metrics
```

---

*GĐ3 — Skill Dependency Map v1.0 — LinhAn 2026-06-18*
