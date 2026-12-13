# Portfolio Summary

**Problem:** First-line IT support engineers spend time interpreting ticket descriptions, reading error screenshots, checking service status and searching troubleshooting articles.

**What I built:** A local multimodal help-desk triage prototype that combines ticket text with screenshot OCR, calls two read-only tools (service status and knowledge article retrieval), tracks case evidence and tool events, and prepares a draft response for human approval.

**Design decision:** I kept operational lookups structured and read-only instead of adding RAG or automated remediation. This makes evidence traceable and limits risk in a classroom prototype.

**Measured result:** The workflow matched the expected behavior in all three predefined functional scenarios: draft for review, clarification for missing evidence, and escalation for tool failure (3/3).

**Limitation:** The test set is very small and synthetic; decision logic is deterministic rather than a production LLM. A real pilot needs authorized enterprise data, broader evaluation, privacy/security controls and human oversight.
