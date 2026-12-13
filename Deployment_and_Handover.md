# Deployment and Handover Note

## Run environment
Python 3.11/3.12, Tesseract OCR installed and on PATH, and packages in requirements.txt. Keep the folder layout unchanged.

## Startup
Create a virtual environment, install requirements, launch Jupyter Notebook, and run `notebooks/IT_Helpdesk_Agent_Demo.ipynb` from top to bottom. For command-line execution, run the example in README.md.

## Configuration and access
No credentials or external service access are required. The current status board and knowledge articles are local synthetic dictionaries. In a pilot, the service owner must provide approved read-only APIs and the platform team must configure a least-privilege service identity. Never store passwords, MFA codes or tokens in case state.

## Ownership and maintenance
The IT service owner maintains status definitions and knowledge articles; the application owner maintains validation, tool schemas, timeouts, audit logging and tests; the help-desk lead owns human review and escalation rules.

## Monitoring and recovery
Monitor OCR failure rate, tool timeout rate, clarification rate, escalation rate, human edit/approval rate and response preparation time. Keep a trace for every case. If OCR or a tool fails, pause or escalate; do not fabricate missing evidence. Provide a manual help-desk fallback.

## Before a workplace pilot
Use representative, anonymized tickets; conduct privacy/security review; connect authenticated ticket/status/KB APIs; test authorization and rate limits; evaluate across issue types and image quality; define retention and audit policies; measure latency/cost; and retain human approval for all employee-facing messages and any consequential changes.
