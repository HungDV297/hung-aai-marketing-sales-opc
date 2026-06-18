# Staging Dashboard Specification — Đặc tả Dashboard

## Tổng quan

Dashboard giám sát hiệu suất marketing & sales trên môi trường staging, cập nhật real-time từ MCP server.

---

## 1. Lead by Source — Lead theo nguồn

**Mục tiêu:** Phân bố lead theo kênh marketing

**Loại biểu đồ:** Pie chart / Bar chart

**Dữ liệu:**
| Trường       | Nguồn                  |
|--------------|------------------------|
| source       | Lead.source            |
| count        | COUNT(Lead.id)         |

**Query mẫu:**
```sql
SELECT source, COUNT(*) as count
FROM lead
WHERE created_at >= NOW() - INTERVAL '30 days'
GROUP BY source
ORDER BY count DESC;
```

**Các nguồn (source):**
- Web Form
- Facebook Ads
- Google Ads
- Zalo OA
- Email Marketing
- Referral
- Event
- Organic Search
- Direct
- Khác

**Làm mới:** Mỗi 5 phút

---

## 2. Pipeline Overview — Tổng quan Pipeline

**Mục tiêu:** Hiển thị các giai đoạn pipeline bán hàng

**Loại biểu đồ:** Funnel chart

**Dữ liệu:**
| Trường         | Nguồn                  |
|----------------|------------------------|
| stage          | Opportunity.stage      |
| count          | COUNT(Opportunity.id)  |
| total_value    | SUM(Opportunity.amount)|

**Query mẫu:**
```sql
SELECT stage, COUNT(*) as count,
       SUM(amount) as total_value
FROM opportunity
WHERE deleted = false
GROUP BY stage
ORDER BY stage_order;
```

**Pipeline stages:**
1. Prospecting — Khai thác
2. Qualification — Đánh giá
3. Proposal — Đề xuất
4. Negotiation — Đàm phán
5. Closed Won — Thành công
6. Closed Lost — Thất bại

**Làm mới:** Thời gian thực

---

## 3. Conversion Rate — Tỷ lệ chuyển đổi

**Mục tiêu:** Đo tỷ lệ chuyển đổi từ lead → opportunity → closed won

**Loại biểu đồ:** Line chart (theo ngày)

**Chỉ số:**
- Lead → Opportunity conversion rate
- Opportunity → Closed Won rate
- Lead → Customer rate

**Query mẫu:**
```sql
SELECT
  DATE(created_at) as day,
  COUNT(*) as total_leads,
  SUM(CASE WHEN status = 'Converted' THEN 1 ELSE 0 END) as converted
FROM lead
WHERE created_at >= NOW() - INTERVAL '30 days'
GROUP BY day
ORDER BY day;
```

**Làm mới:** Mỗi 15 phút

---

## 4. Customer Health — Sức khoẻ khách hàng

**Mục tiêu:** Theo dõi health score và onboarding status

**Loại biểu đồ:** Heatmap / Scatter plot

**Dữ liệu:**
| Trường              | Nguồn                        |
|---------------------|------------------------------|
| customer_name       | Account.name                 |
| health_score        | Account.health_score         |
| onboarding_status   | Account.onboarding_status    |

**Phân loại health score:**
- 🟢 Tốt (76–100)
- 🟡 Trung bình (41–75)
- 🔴 Kém (0–40)

**Phân loại onboarding:**
- Not Started
- In Progress
- Completed
- Failed

**Làm mới:** Mỗi 10 phút

---

## Bố cục Dashboard

```
┌──────────────────────────────────────────────────────┐
│  Header: Staging Dashboard — Cập nhật: [datetime]    │
├──────────────────────┬───────────────────────────────┤
│                      │                               │
│  Lead by Source      │  Pipeline Overview             │
│  [Pie Chart]         │  [Funnel Chart]                │
│                      │                               │
├──────────────────────┴───────────────────────────────┤
│                                                       │
│  Conversion Rate (30 days)                            │
│  [Line Chart]                                         │
│                                                       │
├──────────────────────┬───────────────────────────────┤
│                      │                               │
│  Customer Health     │  System Status                 │
│  [Heatmap]           │  ✅ MCP: OK                    │
│                      │  ✅ EspoCRM: OK                │
│                      │  ✅ DB: OK                     │
│                      │  Rate limit: 45/100            │
└──────────────────────┴───────────────────────────────┘
```

## Công nghệ đề xuất

- **Dashboard tool:** Grafana (kết nối PostgreSQL)
- **Logs & metrics:** Prometheus + Loki
- **Cảnh báo:** Grafana Alerting + Slack webhook
