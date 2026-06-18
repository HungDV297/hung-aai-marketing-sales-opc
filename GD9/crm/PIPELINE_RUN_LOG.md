# PIPELINE RUN LOG

```json
{
  "started_at": "2026-06-18T15:35:53Z",
  "campaign_id": "CAMP-2026-001",
  "health": {
    "ok": true,
    "api_base": "http://127.0.0.1:8082/api/v1",
    "user_id": "606deb9d4f421c68b",
    "lead_total": 29,
    "campaign_access": true,
    "campaign_total": 4,
    "campaign_error": null
  },
  "leads": [
    {
      "id": "6a34105a101f38e85",
      "name": "GD9 Pilot Lead 01",
      "status": "Assigned",
      "score": 85,
      "segment": "SQL",
      "campaignId": "6a340ee6b3cae9861",
      "campaignName": "CAMP-2026-001"
    },
    {
      "id": "6a34105ba0beeece2",
      "name": "GD9 Pilot Lead 02",
      "status": "Assigned",
      "score": 72,
      "segment": "MQL",
      "campaignId": "6a340ee6b3cae9861",
      "campaignName": "CAMP-2026-001"
    },
    {
      "id": "6a34105d253d5deb0",
      "name": "GD9 Pilot Lead 03",
      "status": "In Process",
      "score": 62,
      "segment": "MQL",
      "campaignId": "6a340ee6b3cae9861",
      "campaignName": "CAMP-2026-001"
    },
    {
      "id": "6a34105e756080b55",
      "name": "GD9 Pilot Lead 04",
      "status": "New",
      "score": 48,
      "segment": "NURTURE",
      "campaignId": "6a340ee6b3cae9861",
      "campaignName": "CAMP-2026-001"
    },
    {
      "id": "6a34105f7df8438ba",
      "name": "GD9 Pilot Lead 05",
      "status": "Dead",
      "score": 20,
      "segment": "DISQUALIFIED",
      "campaignId": "6a340ee6b3cae9861",
      "campaignName": "CAMP-2026-001"
    }
  ],
  "opportunity_touch": {
    "id": "6a33f5c23bd192124",
    "stage": "Proposal"
  },
  "customer_touch": {
    "id": "6a33f583b35c1d1b8",
    "health_marker": 86,
    "name": "GreenField Finance"
  },
  "kpi": {
    "pilot_leads_created": 5,
    "mql_count": 3,
    "sql_count": 1,
    "nurture_count": 1,
    "disqualified_count": 1,
    "native_campaign_link_count": 5,
    "permission_bypass": 0,
    "external_actions": 0
  }
}
```
