from __future__ import annotations

import time

from .incidents import STATE
from .pii import summarize_text
from .tracing import get_client, observe

CORPUS = {
    "refund": ["Refunds are available within 7 days with proof of purchase."],
    "monitoring": ["Metrics detect incidents, traces localize them, logs explain root cause."],
    "policy": ["Do not expose PII in logs. Use sanitized summaries only."],
}


@observe(name="rag-retrieval", as_type="retriever", capture_input=False, capture_output=False)
def retrieve(message: str) -> list[str]:
    langfuse = get_client()
    langfuse.update_current_span(
        input={"query": summarize_text(message)},
        metadata={"incident_rag_slow": str(STATE["rag_slow"])},
    )
    if STATE["tool_fail"]:
        langfuse.update_current_span(
            level="ERROR",
            status_message="Vector store timeout",
        )
        raise RuntimeError("Vector store timeout")
    if STATE["rag_slow"]:
        time.sleep(2.5)
    lowered = message.lower()
    for key, docs in CORPUS.items():
        if key in lowered:
            langfuse.update_current_span(
                output={"doc_count": len(docs), "matched_topic": key},
            )
            return docs
    docs = ["No domain document matched. Use general fallback answer."]
    langfuse.update_current_span(
        output={"doc_count": len(docs), "matched_topic": "fallback"},
    )
    return docs
