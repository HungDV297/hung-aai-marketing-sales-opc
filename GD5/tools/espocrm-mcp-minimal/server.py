#!/usr/bin/env python3
"""Minimal staging-only EspoCRM MCP server for GD5.

No delete, bulk export, user-management, raw SQL, shell, or arbitrary-code tools.
"""
from __future__ import annotations

import json
import os
import time
from collections import defaultdict, deque
from datetime import date
from pathlib import Path
from typing import Any, Literal

import httpx
from fastmcp import FastMCP
from pydantic import BaseModel, Field

BASE_URL = os.getenv("ESPOCRM_BASE_URL", "http://127.0.0.1:8082").rstrip("/")
if not BASE_URL.endswith("/api/v1"):
    API_BASE = BASE_URL + "/api/v1"
else:
    API_BASE = BASE_URL
API_KEY = os.getenv("ESPOCRM_API_KEY", "")
DEFAULT_AGENT_ID = os.getenv("MCP_AGENT_ID", "nguyenphuoc")
AUDIT_LOG = Path(os.getenv("MCP_AUDIT_LOG", "/var/log/espocrm-mcp-minimal/audit.jsonl"))
RATE_LIMIT_PER_MINUTE = int(os.getenv("MCP_RATE_LIMIT_PER_MINUTE", "100"))
REQUEST_TIMEOUT = float(os.getenv("MCP_ESPO_TIMEOUT", "15"))
STAGING_HOST_HINTS = ("staging", "127.0.0.1", "localhost", ":8082")

mcp = FastMCP("espocrm-mcp-minimal")
_calls: dict[str, deque[float]] = defaultdict(deque)

AGENT_PERMISSIONS = {
    "alexhormozi": {"aggregate"},
    "alex": {"aggregate"},
    "nguyenphuoc": {"aggregate", "lead", "opportunity", "customer_read"},
    "vyvy": {"lead", "opportunity"},
    "nguyennga": {"customer_read", "customer_write"},
    "linhan": {"aggregate", "lead", "opportunity", "customer_read", "customer_write"},
}

ALLOWED_LEAD_UPDATE_FIELDS = {"status", "description"}
ALLOWED_OPPORTUNITY_STAGES = {"Prospecting", "Qualification", "Proposal", "Negotiation", "Closed Won", "Closed Lost"}
SOURCE_ALIASES = {"Website": "Web Site", "WebSite": "Web Site", "LinkedIn": "Other", "Email": "Email"}
STATUS_ALIASES = {"Qualified": "Assigned", "Won": "Converted", "Lost": "Dead"}


def _agent(agent_id: str | None) -> str:
    return (agent_id or DEFAULT_AGENT_ID).strip().lower().replace("-", "")


def _audit(agent_id: str, tool: str, payload: dict[str, Any]) -> None:
    AUDIT_LOG.parent.mkdir(parents=True, exist_ok=True)
    record = {"ts": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "agent_id": agent_id, "tool": tool, "input": payload}
    with AUDIT_LOG.open("a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False, default=str) + "\n")


def _rate_limit(agent_id: str) -> None:
    now = time.time()
    q = _calls[agent_id]
    while q and now - q[0] > 60:
        q.popleft()
    if len(q) >= RATE_LIMIT_PER_MINUTE:
        raise PermissionError("Rate limit exceeded for this agent.")
    q.append(now)


def _require(agent_id: str, capability: str) -> None:
    perms = AGENT_PERMISSIONS.get(agent_id, set())
    if capability not in perms:
        raise PermissionError(f"Agent '{agent_id}' is not allowed to use capability '{capability}'.")


def _staging_only() -> None:
    if not any(h in BASE_URL for h in STAGING_HOST_HINTS):
        raise PermissionError("Refusing write action: ESPOCRM_BASE_URL does not look like staging/local.")


def _client() -> httpx.Client:
    if not API_KEY:
        raise RuntimeError("Missing ESPOCRM_API_KEY.")
    return httpx.Client(base_url=API_BASE, timeout=REQUEST_TIMEOUT, headers={"X-Api-Key": API_KEY, "Content-Type": "application/json"})


def _request(method: str, path: str, *, params: dict[str, Any] | None = None, data: dict[str, Any] | None = None) -> Any:
    with _client() as client:
        resp = client.request(method, path, params=params, json=data)
        resp.raise_for_status()
        if not resp.content:
            return {"ok": True}
        return resp.json()


def _where(query: str | None = None, field: str = "name") -> list[dict[str, Any]]:
    if not query:
        return []
    return [{"type": "contains", "attribute": field, "value": query}]


def _ensure_campaign(campaign_code: str | None, campaign_name: str | None = None) -> dict[str, Any] | None:
    if not campaign_code:
        return None
    _staging_only()
    name = campaign_name or campaign_code
    found = _request("GET", "/Campaign", params={"maxSize": 200})
    for item in found.get("list", []):
        if item.get("name") == name:
            return {"id": item.get("id"), "name": item.get("name")}
    created = _request("POST", "/Campaign", data={
        "name": name,
        "status": "Planning",
        "type": "Email",
        "description": f"[STAGING CAMPAIGN] {campaign_code}",
    })
    return {"id": created.get("id"), "name": created.get("name") or name}

class LeadData(BaseModel):
    firstName: str = Field(..., max_length=100)
    lastName: str = Field(..., max_length=100)
    status: str = "New"
    source: str | None = None
    accountName: str | None = None
    title: str | None = None
    description: str | None = "Created by espocrm-mcp-minimal staging tool."
    campaign_id: str | None = Field(default=None, description="External campaign code, e.g. CAMP-2026-001.")
    campaign_name: str | None = Field(default=None, description="Human-readable campaign name.")


@mcp.tool
def crm_health_check(agent_id: str | None = None) -> dict[str, Any]:
    a = _agent(agent_id); _rate_limit(a); _audit(a, "crm_health_check", {})
    user = _request("GET", "/App/user")
    lead_probe = _request("GET", "/Lead", params={"maxSize": 1})
    try:
        campaign_probe = _request("GET", "/Campaign", params={"maxSize": 1})
    except Exception as exc:
        campaign_probe = {"ok": False, "message": str(exc)}
    return {
        "ok": bool(user) and isinstance(lead_probe.get("total"), int) and campaign_probe.get("ok", True) is not False,
        "api_base": API_BASE,
        "user_id": user.get("user", {}).get("id") or user.get("id"),
        "lead_total": lead_probe.get("total"),
        "campaign_access": campaign_probe.get("ok", True) is not False,
        "campaign_total": campaign_probe.get("total"),
        "campaign_error": campaign_probe.get("message"),
    }
@mcp.tool
def crm_get_schema(agent_id: str | None = None) -> dict[str, Any]:
    """Return a compact schema sample for Lead and Opportunity."""
    a = _agent(agent_id); _require(a, "aggregate"); _rate_limit(a); _audit(a, "crm_get_schema", {})
    return {
        "Lead_sample": _request("GET", "/Lead", params={"maxSize": 1}),
        "Opportunity_sample": _request("GET", "/Opportunity", params={"maxSize": 1}),
    }


@mcp.tool
def crm_get_pipeline(agent_id: str | None = None) -> dict[str, Any]:
    """Return opportunity counts and amounts grouped by stage."""
    a = _agent(agent_id); _require(a, "aggregate"); _rate_limit(a); _audit(a, "crm_get_pipeline", {})
    data = _request("GET", "/Opportunity", params={"maxSize": 200})
    summary: dict[str, dict[str, Any]] = {}
    for item in data.get("list", []):
        stage = item.get("stage") or "Unknown"
        row = summary.setdefault(stage, {"count": 0, "amount": 0})
        row["count"] += 1; row["amount"] += item.get("amount") or 0
    return {"total": data.get("total", 0), "byStage": summary}


@mcp.tool
def crm_get_campaign_by_name(name: str, agent_id: str | None = None) -> dict[str, Any]:
    a = _agent(agent_id); _require(a, "aggregate"); _rate_limit(a); _audit(a, "crm_get_campaign_by_name", {"name": name})
    data = _request("GET", "/Campaign", params={"maxSize": 200})
    matches = [item for item in data.get("list", []) if item.get("name") == name]
    return {"total": len(matches), "list": matches}

@mcp.tool
def crm_search_leads(query: str | None = None, stage: str | None = None, assigned_to: str | None = None, agent_id: str | None = None) -> dict[str, Any]:
    a = _agent(agent_id); _require(a, "lead"); _rate_limit(a); _audit(a, "crm_search_leads", {"query": query, "stage": stage, "assigned_to": assigned_to})
    where = _where(query)
    if stage: where.append({"type": "equals", "attribute": "status", "value": stage})
    return _request("GET", "/Lead", params={"maxSize": 50, "where": json.dumps(where) if where else None})


@mcp.tool
def crm_get_lead(id: str, agent_id: str | None = None) -> dict[str, Any]:
    a = _agent(agent_id); _require(a, "lead"); _rate_limit(a); _audit(a, "crm_get_lead", {"id": id})
    return _request("GET", f"/Lead/{id}")


@mcp.tool
def crm_create_test_lead(data: LeadData, agent_id: str | None = None) -> dict[str, Any]:
    a = _agent(agent_id); _require(a, "lead"); _staging_only(); _rate_limit(a); _audit(a, "crm_create_test_lead", data.model_dump())
    payload = data.model_dump(exclude_none=True)
    campaign_code = payload.pop("campaign_id", None)
    campaign_name = payload.pop("campaign_name", None)
    if payload.get("source") in SOURCE_ALIASES:
        payload["source"] = SOURCE_ALIASES[payload["source"]]
    if payload.get("status") in STATUS_ALIASES:
        payload["status"] = STATUS_ALIASES[payload["status"]]
    campaign = _ensure_campaign(campaign_code, campaign_name)
    if campaign and campaign.get("id"):
        payload["campaignId"] = campaign["id"]
        payload["campaignName"] = campaign.get("name")
    payload["description"] = (payload.get("description") or "") + "\n[STAGING TEST LEAD]"
    return _request("POST", "/Lead", data=payload)


@mcp.tool
def crm_update_test_lead(id: str, data: dict[str, Any], agent_id: str | None = None) -> dict[str, Any]:
    a = _agent(agent_id); _require(a, "lead"); _staging_only(); _rate_limit(a); _audit(a, "crm_update_test_lead", {"id": id, "data": data})
    payload = {k: v for k, v in data.items() if k in ALLOWED_LEAD_UPDATE_FIELDS}
    if not payload: raise ValueError("Only status and description are allowed for lead updates.")
    return _request("PUT", f"/Lead/{id}", data=payload)


@mcp.tool
def crm_add_lead_note(id: str, note: str, agent_id: str | None = None) -> dict[str, Any]:
    a = _agent(agent_id); _require(a, "lead"); _staging_only(); _rate_limit(a); _audit(a, "crm_add_lead_note", {"id": id, "note": note})
    return _request("POST", "/Note", data={"type": "Post", "parentType": "Lead", "parentId": id, "post": note[:2000]})


@mcp.tool
def crm_set_next_action(id: str, action: str, date: str, agent_id: str | None = None) -> dict[str, Any]:
    a = _agent(agent_id); _require(a, "lead"); _staging_only(); _rate_limit(a); _audit(a, "crm_set_next_action", {"id": id, "action": action, "date": date})
    user_id = _request("GET", "/App/user").get("user", {}).get("id") or _request("GET", "/App/user").get("id")
    payload = {"name": action[:255], "dateEndDate": date, "parentType": "Lead", "parentId": id, "status": "Not Started"}
    if user_id:
        payload["assignedUserId"] = user_id
    return _request("POST", "/Task", data=payload)


@mcp.tool
def crm_search_opportunities(query: str | None = None, stage: str | None = None, assigned_to: str | None = None, agent_id: str | None = None) -> dict[str, Any]:
    a = _agent(agent_id); _require(a, "opportunity"); _rate_limit(a); _audit(a, "crm_search_opportunities", {"query": query, "stage": stage, "assigned_to": assigned_to})
    where = _where(query)
    if stage: where.append({"type": "equals", "attribute": "stage", "value": stage})
    return _request("GET", "/Opportunity", params={"maxSize": 50, "where": json.dumps(where) if where else None})


@mcp.tool
def crm_get_opportunity(id: str, agent_id: str | None = None) -> dict[str, Any]:
    a = _agent(agent_id); _require(a, "opportunity"); _rate_limit(a); _audit(a, "crm_get_opportunity", {"id": id})
    return _request("GET", f"/Opportunity/{id}")


@mcp.tool
def crm_update_opportunity_stage_staging(id: str, stage: str, agent_id: str | None = None) -> dict[str, Any]:
    a = _agent(agent_id); _require(a, "opportunity"); _staging_only(); _rate_limit(a); _audit(a, "crm_update_opportunity_stage_staging", {"id": id, "stage": stage})
    if stage not in ALLOWED_OPPORTUNITY_STAGES: raise ValueError("Unsupported opportunity stage.")
    return _request("PUT", f"/Opportunity/{id}", data={"stage": stage})


@mcp.tool
def crm_get_customer(id: str, agent_id: str | None = None) -> dict[str, Any]:
    a = _agent(agent_id); _require(a, "customer_read"); _rate_limit(a); _audit(a, "crm_get_customer", {"id": id})
    return _request("GET", f"/Account/{id}")


@mcp.tool
def crm_update_onboarding_status_staging(id: str, status: str, agent_id: str | None = None) -> dict[str, Any]:
    a = _agent(agent_id); _require(a, "customer_write"); _staging_only(); _rate_limit(a); _audit(a, "crm_update_onboarding_status_staging", {"id": id, "status": status})
    current = _request("GET", f"/Account/{id}")
    desc = (current.get("description") or "") + f"\n[onboarding_status:{status}]"
    return _request("PUT", f"/Account/{id}", data={"description": desc})


@mcp.tool
def crm_update_customer_health_staging(id: str, score: int, agent_id: str | None = None) -> dict[str, Any]:
    a = _agent(agent_id); _require(a, "customer_write"); _staging_only(); _rate_limit(a); _audit(a, "crm_update_customer_health_staging", {"id": id, "score": score})
    if score < 0 or score > 100: raise ValueError("score must be 0..100")
    current = _request("GET", f"/Account/{id}")
    desc = (current.get("description") or "") + f"\n[customer_health:{score}]"
    return _request("PUT", f"/Account/{id}", data={"description": desc})


@mcp.tool
def crm_get_pipeline_summary(date_range: str | None = None, agent_id: str | None = None) -> dict[str, Any]:
    return crm_get_pipeline(agent_id=agent_id)


@mcp.tool
def crm_get_data_quality_summary(agent_id: str | None = None) -> dict[str, Any]:
    a = _agent(agent_id); _require(a, "aggregate"); _rate_limit(a); _audit(a, "crm_get_data_quality_summary", {})
    out = {}
    for entity in ["Lead", "Account", "Opportunity", "Contact"]:
        data = _request("GET", f"/{entity}", params={"maxSize": 200})
        missing_name = sum(1 for x in data.get("list", []) if not x.get("name"))
        out[entity] = {"total": data.get("total", 0), "sampleSize": len(data.get("list", [])), "missingNameInSample": missing_name}
    return out


if __name__ == "__main__":
    mcp.run()
