#!/usr/bin/env python3
"""Try multiple approaches to reach EspoCRM staging API."""
import os, sys, json

# Method 1: Direct HTTP via urllib
try:
    import urllib.request
    API_KEY = open('/root/.hermes/espocrm-staging-api.env').read().strip()
    for line in API_KEY.split('\n'):
        if 'API_KEY=' in line:
            key = line.split('=',1)[1].strip()
        elif 'BASE_URL=' in line:
            url = line.split('=',1)[1].strip()
    
    url = (url or 'http://127.0.0.1:8082').rstrip('/')
    req = urllib.request.Request(
        f'{url}/api/v1/?maxSize=20000',
        headers={'X-Api-Key': key, 'Content-Type': 'application/json'}
    )
    with urllib.request.urlopen(req, timeout=5) as r:
        print('METHOD1_OK:', r.status)
except Exception as e:
    print(f'METHOD1_FAIL: {e}', file=sys.stderr)

# Method 2: Try httpx
try:
    import httpx
    r = httpx.get(f'{url}/api/v1/', headers={'X-Api-Key': key}, timeout=5)
    print(f'METHOD2_OK: {r.status_code}')
except Exception as e:
    print(f'METHOD2_FAIL: {e}', file=sys.stderr)

# Method 3: Try requests
try:
    import requests
    r = requests.get(f'{url}/api/v1/', headers={'X-Api-Key': key}, timeout=5)
    print(f'METHOD3_OK: {r.status_code}')
except Exception as e:
    print(f'METHOD3_FAIL: {e}', file=sys.stderr)

print('ALL_METHODS_DONE')
