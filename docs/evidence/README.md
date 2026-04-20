# Evidence Capture Guide

Store the required screenshots in this folder using these filenames:

- `correlation-id-log.png`
- `pii-redaction-log.png`
- `langfuse-trace-waterfall.png`
- `langfuse-trace-list.png`
- `dashboard-6-panels.png`
- `alert-rules.png`

Minimum evidence checklist:

- Correlation ID visible in JSON logs
- PII redaction visible in logs
- Langfuse trace list with at least 10 traces
- One full Langfuse waterfall trace
- Dashboard showing all 6 required panels
- Alert rules linked to `docs/alerts.md`

Local verification values already achieved in this workspace:

- `python scripts/validate_logs.py` reports `100/100`
- PII leaks detected: `0`
- Sample metrics snapshot: `traffic=3`, `latency_p95=150ms`, `error_rate=0%`, `total_cost_usd=0.0059`
