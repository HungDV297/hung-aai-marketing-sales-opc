#!/usr/bin/env python3
"""Query EspoCRM staging API for leads to use in Workflow B."""
import os, sys, json, urllib.request

# Read API key
api_key = None
with open('/root/.hermes/espocrm-staging-api.env') as f:
    for line in f:
        if line.startswith('ESPOCRM_API_KEY='):
            api_key = line.strip().split('=', 1)[1].strip("'\"")
        elif line.startswith('ESPOCRM_BASE_URL='):
            BASE_URL = line.strip().split('=', 1)[1].strip("'\"")

BASE_URL = BASE_URL or 'http://127.0.0.1:8082'
BASE_URL = BASE_URL.rstrip('/')

def api(path, params=None):
    url = f"{BASE_URL}/api/v1{path}"
    if params:
        qs = '&'.join(f'{k}={v}' for k,v in params.items())
        url = f"{url}?{qs}"
    req = urllib.request.Request(url, headers={
        'X-Api-Key': api_key or '',
        'Content-Type': 'application/json'
    })
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode())

# Check health
print("=== HEALTH CHECK ===")
try:
    h = api('')
    print(f"Health: {type(h).__name__}")
except Exception as e:
    print(f"Health ERROR: {e}")
    sys.exit(1)

# Get leads
print("\n=== LEADS ===")
try:
    leads_resp = api('/Lead', {'maxSize': '20', 'offset': '0', 'orderBy': 'createdAt', 'order': 'DESC'})
    total = leads_resp.get('total', 0)
    print(f"Total leads: {total}")
    
    leads_list = leads_resp.get('list', [])
    for lead in leads_list:
        lead_id = lead.get('id', 'N/A')
        name = lead.get('name', 'N/A')
        email = lead.get('emailAddress', 'N/A')
        phone = lead.get('phoneNumber', 'N/A')
        source = lead.get('leadSource', 'N/A')
        status = lead.get('status', 'N/A')
        industry = lead.get('industry', 'N/A')
        created = lead.get('createdAt', 'N/A')
        print(f"  ID: {lead_id} | Name: {name} | Source: {source} | Status: {status} | Industry: {industry}")
except Exception as e:
    print(f"Lead query ERROR: {e}")
    # Fallback: show what fields are available
    try:
        schema = api('/Lead?select=id,name,emailAddress,phoneNumber,leadSource,status')
        print(json.dumps(schema, indent=2, ensure_ascii=False)[:1000])
    except Exception as e2:
        print(f"Fallback error: {e2}")
