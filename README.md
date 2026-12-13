# Multimodal AI Agent for IT Help-Desk Issue Triage

**Domain:** IT / Infrastructure (synthetic academic prototype)

## What it does
A help-desk employee supplies a ticket description and an error screenshot. The workflow OCRs the screenshot, classifies the issue, checks a simulated service-status board, retrieves a simulated troubleshooting article, and drafts a response for human approval.

## Capstone requirement mapping
- Two modalities: ticket text + screenshot image (OCR).
- Agent decision: choose a service and KB lookup; ask for clarification if image is missing/unreadable; escalate on tool timeout.
- Two callable tools: `lookup_service_status` and `retrieve_troubleshooting_article`.
- State and memory: case state, evidence, tool results, event trace and review status are retained in the returned case object. No cross-case personal memory is needed.
- Application controls: case-ID validation, service allowlist, read-only tools, simulated timeout, and human approval gate.
- Evidence: OCR output, status timestamp, KB source ID and event trace.
- Evaluation: fixed baseline and three reproducible scenarios in `tests/evaluation_cases.csv`.

## Folder structure
- `src/helpdesk_agent.py` — agent workflow and tools
- `notebooks/IT_Helpdesk_Agent_Demo.ipynb` — runnable demonstration
- `data/sample_images/` — synthetic screenshot inputs
- `figures/` — system overview and execution-flow diagrams
- `reports/` — presubmission, evaluation, final technical report and scenario results
- `presentation/` — final demonstration slides

## Setup (Windows)
1. Install Python 3.11 or 3.12 (64-bit).
2. Install Tesseract OCR for Windows and ensure `tesseract.exe` is on PATH. If installed elsewhere, configure `pytesseract.pytesseract.tesseract_cmd` in `src/helpdesk_agent.py`.
3. Open Command Prompt in this project folder and run:
   `python -m venv .venv`
   `.venv\Scripts\activate`
   `python -m pip install --upgrade pip`
   `python -m pip install -r requirements.txt`
   `jupyter notebook`
4. Open `notebooks/IT_Helpdesk_Agent_Demo.ipynb` and run all cells from top to bottom. Keep the project folder structure intact.

## Run from command line
`python src/helpdesk_agent.py --case HD-1001 --ticket "I cannot connect to the company VPN from my laptop" --image data/sample_images/vpn_error_809.png`

Simulate a tool failure with `--timeout`.

## Important scope and limitations
This prototype uses transparent rule-based orchestration rather than a hosted generative LLM. It demonstrates multimodal evidence processing, agent-style next-action selection, tool calls, state, controls, recovery, and human review. All records and tools are synthetic and read-only. It does not connect to a real help-desk platform, modify user accounts, reset passwords, or change devices. For a workplace pilot, replace fixtures with approved authenticated APIs and consider a governed multimodal LLM only after evaluation and security review.

## Individual submission checklist
- Replace `[Your Name]` in the presubmission and presentation.
- Verify the notebook on your own computer and retain screenshots of the three runs.
- Update both diagrams if you change the implementation.
- Upload this folder to your individual GitHub repository; include the repository URL in your final submission.
- Be prepared to explain OCR, both tools, the decision logic, application controls, baseline, exceptions, and limitations.
