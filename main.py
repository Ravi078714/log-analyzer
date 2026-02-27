from log_analyzer import analyze_log

log = {
  "timestamp": "2026-02-27T14:10:00Z",
  "service": "payment-service",
  "level": "ERROR",
  "event": "DB_TIMEOUT",
  "trace_id": "trace-991",
  "metadata": {
    "component": "database",
    "operation": "process_payment",
    "error_code": "CONNECTION_TIMEOUT",
    "duration_ms": 3100,
    "dependency": "payment-db",
    "resource": {
      "cpu": 91,
      "memory": 84
    }
  }
}

result = analyze_log(log)

print(result)