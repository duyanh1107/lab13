# Day 13 Observability Lab Report

> **Instruction**: Fill in all sections below. This report is designed to be parsed by an automated grading assistant. Ensure all tags (e.g., `[GROUP_NAME]`) are preserved.

## 1. Team Metadata
- [GROUP_NAME]: Nguyen Duy Anh
- [REPO_URL]: https://github.com/duyanh1107/lab13
- [MEMBERS]:
  - Member A: Nguyen Duy Anh | Role: Logging & PII
  - Member B: Nguyen Duy Anh | Role: Tracing & Enrichment
  - Member C: Nguyen Duy Anh | Role: SLO & Alerts
  - Member D: Nguyen Duy Anh | Role: Load Test & Dashboard
  - Member E: Nguyen Duy Anh | Role: Demo & Report

---

## 2. Group Performance (Auto-Verified)
- [VALIDATE_LOGS_FINAL_SCORE]: 100/100
- [TOTAL_TRACES_COUNT]: 23 - 30+ (after injection rag-slow)
- [PII_LEAKS_FOUND]: 0

---

## 3. Technical Evidence (Group)

### 3.1 Logging & Tracing
- [EVIDENCE_CORRELATION_ID_SCREENSHOT]: docs/evidence/correlation-id-log.png
- [EVIDENCE_PII_REDACTION_SCREENSHOT]: docs/evidence/pii-redaction-log.png
- [EVIDENCE_TRACE_WATERFALL_SCREENSHOT]: docs/evidence/langfuse-trace-waterfall.png
- [TRACE_WATERFALL_EXPLANATION]: The most interesting span should be the retrieval step. In the `rag_slow` scenario, that span becomes the dominant contributor to end-to-end latency and proves whether the bottleneck is retrieval instead of model generation.

### 3.2 Dashboard & SLOs
- [DASHBOARD_6_PANELS_SCREENSHOT]: docs/evidence/dashboard-6-panels-1.png; docs/evidence/dashboard-6-panels-2.png; docs/evidence/dashboard-6-panels-3.png; docs/evidence/dashboard-6-panels-4.png
- [SLO_TABLE]:
| SLI | Target | Window | Current Value |
|---|---:|---|---:|
| Latency P95 | < 3000ms | 28d | 150ms |
| Error Rate | < 2% | 28d | 0% |
| Cost Budget | < $2.5/day | 1d | $0.0059 |

### 3.3 Alerts & Runbook
- [ALERT_RULES_SCREENSHOT]: docs/evidence/alert-rules.png
- [SAMPLE_RUNBOOK_LINK]: docs/alerts.md#1-high-latency-p95

---

## 4. Incident Response (Group)
- [SCENARIO_NAME]: rag_slow
- [SYMPTOMS_OBSERVED]: High end-to-end latency, elevated P95 response time, and visibly slower retrieval before response generation
- [ROOT_CAUSE_PROVED_BY]: Langfuse trace `1e2b64538fea3b08` shows the `rag-retrieval` observation taking 2.50s out of the 2.65s end-to-end latency; matching log correlation_id: `req-03a5d359`.
- [FIX_ACTION]: Disable the incident toggle, reduce retrieval overhead, and trim prompt context for large queries
- [PREVENTIVE_MEASURE]: Keep the high-latency alert enabled, monitor retrieval span duration separately, and define a fallback retrieval path

---

## 5. Individual Contributions & Evidence

### [MEMBER_A_NAME]: Nguyen Duy Anh
- [TASKS_COMPLETED]: Implemented correlation ID middleware, request log enrichment, PII scrubbing, and validator-ready structured logging
- [EVIDENCE_LINK]: https://github.com/duyanh1107/lab13

### [MEMBER_B_NAME]: Nguyen Duy Anh
- [TASKS_COMPLETED]: Configure tracing flow, capture Langfuse traces, annotate one waterfall trace, and confirm total trace count
- [EVIDENCE_LINK]: https://github.com/duyanh1107/lab13

### [MEMBER_C_NAME]: Nguyen Duy Anh
- [TASKS_COMPLETED]: Finalize SLO review, validate alert rules, and link the runbook evidence
- [EVIDENCE_LINK]: https://github.com/duyanh1107/lab13

### [MEMBER_D_NAME]: Nguyen Duy Anh
- [TASKS_COMPLETED]: Run load tests, build the six dashboard panels, and export dashboard screenshots
- [EVIDENCE_LINK]: https://github.com/duyanh1107/lab13

### [MEMBER_E_NAME]: Nguyen Duy Anh
- [TASKS_COMPLETED]: Present the incident response story, collect screenshots, and finalize the report before submission
- [EVIDENCE_LINK]: https://github.com/duyanh1107/lab13

---

## 6. Bonus Items (Optional)
- [BONUS_COST_OPTIMIZATION]: Not completed locally
- [BONUS_AUDIT_LOGS]: Not completed locally
- [BONUS_CUSTOM_METRIC]: Not completed locally
