#!/usr/bin/env python3
import importlib.util, os
os.environ.setdefault('ESPOCRM_BASE_URL','http://127.0.0.1:8082')
if 'ESPOCRM_API_KEY' not in os.environ:
    for line in open('/root/.hermes/espocrm-staging-api.env'):
        if line.startswith('ESPOCRM_API_KEY='):
            os.environ['ESPOCRM_API_KEY']=line.strip().split('=',1)[1]
spec=importlib.util.spec_from_file_location('server','server.py')
mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
health=mod.crm_health_check(agent_id='nguyenphuoc')
print('health ok', health.get('ok'), health)
leads=mod._request('GET','/Lead',params={'maxSize':2})
print('lead total', leads.get('total'))
assert leads.get('total',0) >= 5
lead_id=leads['list'][0]['id']
print('lead id', mod._request('GET',f'/Lead/{lead_id}')['id'])
mod._require('alexhormozi','aggregate')
try:
    mod._require('vyvy','aggregate')
    raise SystemExit('permission test failed')
except PermissionError:
    print('permission deny ok')
print('forbidden tools absent', all(not hasattr(mod, name) for name in ['delete_entity','bulk_delete','bulk_export','run_raw_query','create_user']))
