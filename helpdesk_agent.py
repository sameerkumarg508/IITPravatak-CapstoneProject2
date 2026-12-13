"""Synthetic multimodal IT help-desk triage agent for IITM Capstone Project II.
All tools and records are local simulations; no real IT actions are executed.
"""
from __future__ import annotations
import re, json, time
from pathlib import Path
from datetime import datetime, timezone
from typing import Optional, Dict, Any

SERVICE_STATUS = {
    "vpn": {"status": "operational", "incident_id": None, "last_checked": "2026-12-13T10:00:00Z", "note": "No active VPN outage in the simulated status board."},
    "email": {"status": "degraded", "incident_id": "INC-2041", "last_checked": "2026-12-13T10:00:00Z", "note": "Intermittent sign-in failures are under investigation."},
    "identity": {"status": "operational", "incident_id": None, "last_checked": "2026-12-13T10:00:00Z", "note": "Identity service is responding normally."},
    "laptop": {"status": "operational", "incident_id": None, "last_checked": "2026-12-13T10:00:00Z", "note": "Endpoint management service is operational."},
}
KNOWLEDGE_BASE = {
    "VPN-809": {"title": "VPN connection error 809", "symptoms": "VPN tunnel cannot be established; connection may be blocked by network or firewall.", "steps": ["Confirm the employee is connected to the internet.", "Ask the employee to disconnect and reconnect the VPN once.", "Check whether the issue occurs on another trusted network.", "Collect VPN client version and timestamp if the issue persists."], "caution": "Do not ask the employee to disable endpoint protection or bypass security controls.", "source": "KB-VPN-009, simulated internal article, section 2"},
    "VPN-AUTH": {"title": "VPN authentication failure", "symptoms": "Credentials or multi-factor authentication are rejected.", "steps": ["Confirm the username format, without asking for the password.", "Check identity service status.", "Ask the employee to retry MFA once and record the exact error."], "caution": "Never request passwords, MFA codes, or recovery codes.", "source": "KB-IAM-014, simulated internal article, section 1"},
    "EMAIL-LOGIN": {"title": "Email sign-in problems", "symptoms": "Email login is intermittent or unavailable.", "steps": ["Check the service status board for an active incident.", "If an incident is active, share its reference and avoid repeated password resets.", "If no incident exists, collect client, browser, and timestamp details."], "caution": "Do not request credentials or MFA codes.", "source": "KB-EMAIL-006, simulated internal article, section 3"},
    "GENERIC": {"title": "General first-line troubleshooting", "symptoms": "Insufficient evidence to identify a specific fault.", "steps": ["Record the exact error text and time observed.", "Confirm affected device, application, and network.", "Check service status before suggesting local changes."], "caution": "Do not make configuration changes without an authorised technician.", "source": "KB-GEN-001, simulated internal article, section 1"},
}

class ToolError(RuntimeError): pass

def validate_case_id(case_id: str) -> str:
    if not isinstance(case_id, str) or not re.fullmatch(r"HD-[0-9]{4,8}", case_id):
        raise ValueError("case_id must match HD- followed by 4 to 8 digits")
    return case_id

def lookup_service_status(service: str, simulate_timeout: bool=False) -> Dict[str, Any]:
    """Tool 1: read-only lookup against a simulated service status board."""
    service = str(service).strip().lower()
    if service not in SERVICE_STATUS:
        raise ValueError(f"Unsupported service. Allowed: {', '.join(SERVICE_STATUS)}")
    if simulate_timeout:
        raise ToolError("Simulated status-board timeout")
    return {"service": service, **SERVICE_STATUS[service]}

def retrieve_troubleshooting_article(issue_code: str) -> Dict[str, Any]:
    """Tool 2: retrieve a simulated approved troubleshooting article."""
    key = str(issue_code).strip().upper()
    if key not in KNOWLEDGE_BASE:
        key = "GENERIC"
    return {"article_id": key, **KNOWLEDGE_BASE[key]}

def extract_image_evidence(image_path: Optional[str]) -> Dict[str, Any]:
    """OCR image evidence. Requires Tesseract binary + pytesseract; never guesses if OCR fails."""
    if not image_path:
        return {"readable": False, "text": "", "error_code": None, "reason": "No screenshot supplied"}
    p = Path(image_path)
    if not p.exists():
        return {"readable": False, "text": "", "error_code": None, "reason": "Screenshot file not found"}
    try:
        from PIL import Image
        import pytesseract
        raw = pytesseract.image_to_string(Image.open(p))
        raw = re.sub(r"\s+", " ", raw).strip()
        if len(raw) < 5:
            return {"readable": False, "text": raw, "error_code": None, "reason": "OCR returned too little text"}
        match = re.search(r"\b(?:809|800|AUTH[_ -]?FAIL|ERR[_ -]?\d{3,5})\b", raw, re.I)
        return {"readable": True, "text": raw, "error_code": match.group(0).upper().replace(" ", "-") if match else None, "reason": None}
    except Exception as exc:
        return {"readable": False, "text": "", "error_code": None, "reason": f"OCR unavailable or failed: {type(exc).__name__}"}

def classify_issue(ticket_text: str, image_text: str="") -> Dict[str, str]:
    text = f"{ticket_text} {image_text}".lower()
    if "vpn" in text or "809" in text:
        code = "VPN-809" if "809" in text else "VPN-AUTH" if any(x in text for x in ["mfa", "authentication", "credentials", "sign in"]) else "VPN-809"
        return {"category": "VPN connectivity", "service": "vpn", "article_code": code, "priority": "P2"}
    if "email" in text or "outlook" in text:
        return {"category": "Email access", "service": "email", "article_code": "EMAIL-LOGIN", "priority": "P2"}
    if "password" in text or "mfa" in text or "identity" in text:
        return {"category": "Identity and access", "service": "identity", "article_code": "VPN-AUTH", "priority": "P2"}
    return {"category": "General IT issue", "service": "laptop", "article_code": "GENERIC", "priority": "P3"}

def run_baseline(ticket_text: str) -> Dict[str, Any]:
    """Baseline: text-only keyword classification; no screenshot or tools."""
    label = classify_issue(ticket_text)
    return {"classification": label["category"], "next_step": "Route to first-line support using keyword classification.", "tools_used": 0, "status": "baseline_complete"}

def run_agent(case_id: str, ticket_text: str, image_path: Optional[str]=None, *, simulate_timeout: bool=False) -> Dict[str, Any]:
    """Single-agent workflow. Decisions are explicit and auditable; proposed response needs human approval."""
    case_id = validate_case_id(case_id)
    state = {"case_id": case_id, "created_at": datetime.now(timezone.utc).isoformat(), "status": "processing", "events": [], "evidence": {"ticket_text": ticket_text, "image_path": image_path}, "tool_results": {}}
    if not isinstance(ticket_text, str) or len(ticket_text.strip()) < 10:
        state.update(status="needs_clarification", clarification="Please provide a short description of the affected application, device, and exact error.")
        state["events"].append("Application validation: ticket description too short; tools not called.")
        return state
    image = extract_image_evidence(image_path)
    state["evidence"]["image_ocr"] = image
    state["events"].append("Image processing: " + ("OCR text extracted." if image["readable"] else image["reason"] + "."))
    if image_path and not image["readable"]:
        state.update(status="needs_clarification", clarification="Please upload a clearer screenshot or paste the exact error text. No service changes were made.")
        return state
    if not image_path:
        state.update(status="needs_clarification", clarification="Please attach the error screenshot or paste the exact error code so the issue can be checked against visual evidence.")
        return state
    issue = classify_issue(ticket_text, image.get("text", ""))
    state["classification"] = issue
    state["events"].append(f"Agent decision: classified as {issue['category']}; selected read-only status and KB lookups.")
    try:
        status = lookup_service_status(issue["service"], simulate_timeout=simulate_timeout)
        state["tool_results"]["service_status"] = status
        state["events"].append(f"Tool 1 success: service status={status['status']}.")
    except (ToolError, ValueError) as exc:
        state["tool_results"]["service_status_error"] = str(exc)
        state["events"].append(f"Tool 1 failure: {exc}.")
        state.update(status="escalated", escalation_reason="Service status could not be verified; human support engineer must check the live service board.")
        return state
    article = retrieve_troubleshooting_article(issue["article_code"])
    state["tool_results"]["knowledge_article"] = article
    state["events"].append(f"Tool 2 success: retrieved {article['article_id']}.")
    if status["status"] == "degraded":
        recommendation = f"A known {status['service']} service issue is recorded ({status.get('incident_id')}). Share the incident reference and monitor the approved status channel; avoid unnecessary account resets."
    else:
        recommendation = "No active service degradation is recorded. Follow the approved first-line checks below and collect results if the issue persists."
    draft = {
        "subject": f"Update on your IT support request {case_id}",
        "summary": f"We reviewed your ticket and screenshot. The issue is classified as {issue['category']}.",
        "service_check": recommendation,
        "suggested_steps": article["steps"],
        "safety_note": article["caution"],
        "source_references": [f"Status board: {status['service']} ({status['last_checked']})", article["source"]],
        "human_review_required": True,
        "approval_note": "This is a draft only. A support engineer must verify evidence and approve before sending."
    }
    state["draft_response"] = draft
    state.update(status="awaiting_human_review", finish_reason="Evidence gathered; draft prepared for human approval.")
    state["events"].append("Application control: validated tool arguments and output fields; no write/action tool is enabled.")
    state["events"].append("Human gate: draft held for support engineer approval.")
    return state

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--case", default="HD-1001")
    parser.add_argument("--ticket", default="I cannot connect to the company VPN from my laptop.")
    parser.add_argument("--image", default="data/sample_images/vpn_error_809.png")
    parser.add_argument("--timeout", action="store_true")
    args = parser.parse_args()
    result = run_agent(args.case, args.ticket, args.image, simulate_timeout=args.timeout)
    print(json.dumps(result, indent=2))
