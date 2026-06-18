# LOAD TEST REPORT

Test: 100 sequential EspoCRM API reads (`GET /Lead?maxSize=1`)

Result: PASS

```json
{
  "requests": 100,
  "errors": 0,
  "duration_sec": 14.993,
  "avg_ms": 149.93,
  "max_ms": 230.04
}
```

Scope: basic smoke/load only, not a stress test.
