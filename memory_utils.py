"""
BrightPath Training — Memory Update Utilities
---------------------------------------------
Handles writing back to .md memory files after each pipeline run.
Uses structured append format to keep files consistent and readable.
Imported by app.py and orchestrator.py.
"""

from pathlib import Path
from datetime import datetime

BASE   = Path(__file__).parent
MEMORY = BASE / "memory"


def _today():
    return datetime.now().strftime("%Y-%m-%d")


def _timestamp():
    return datetime.now().strftime("%Y-%m-%d %H:%M")


def append_to_file(filename: str, content: str):
    """Append a block of text to a memory file."""
    path = MEMORY / filename
    if path.exists():
        existing = path.read_text(encoding="utf-8")
        path.write_text(existing + "\n" + content, encoding="utf-8")


def update_decision_log(event: str, agent: str, action: str, reason: str, status: str):
    """Append a new entry to decision_log.md."""
    entry = f"""
## {_timestamp()}
**Event:** {event}
**Agent:** {agent}
**Action:** {action}
**Reason:** {reason}
**Status:** {status}
"""
    append_to_file("decision_log.md", entry)


def update_customer_history(contact: str, update_lines: list):
    """
    Append an update block to a specific customer's section in customer_history.md.
    update_lines is a list of strings to append under the contact's entry.
    """
    path = MEMORY / "customer_history.md"
    if not path.exists():
        return

    content = path.read_text(encoding="utf-8")
    update_block = f"\n**Update {_today()}:**\n" + "\n".join(f"- {line}" for line in update_lines)

    # Find the customer section and append before the next --- separator
    if f"## {contact}" in content:
        # Insert update before the next --- or end of file
        parts = content.split(f"## {contact}", 1)
        after = parts[1]
        if "---" in after:
            section, rest = after.split("---", 1)
            new_content = parts[0] + f"## {contact}" + section + update_block + "\n\n---" + rest
        else:
            new_content = content + update_block
        path.write_text(new_content, encoding="utf-8")
    else:
        # Contact not found — append as new entry
        new_entry = f"\n---\n\n## {contact}\n**First logged:** {_today()}\n{update_block}\n"
        append_to_file("customer_history.md", new_entry)


def add_open_task(task: str, priority: str = "MEDIUM"):
    """Append a new task to open_tasks.md under the correct priority section."""
    path = MEMORY / "open_tasks.md"
    if not path.exists():
        return

    content = path.read_text(encoding="utf-8")
    task_line = f"- [ ] {task} — **added {_today()}**\n"
    section = f"## {priority} PRIORITY"

    if section in content:
        content = content.replace(section, section + "\n" + task_line, 1)
    else:
        content += f"\n## {priority} PRIORITY\n\n{task_line}"

    path.write_text(content, encoding="utf-8")


def update_sales_notes(company: str, contact: str, update_lines: list):
    """Append a sales activity update to sales_notes.md."""
    lines = "\n".join(f"- {line}" for line in update_lines)
    entry = f"""
### {_today()} — {company}
{lines}
"""
    append_to_file("sales_notes.md", entry)


# ══════════════════════════════════════════════════════════════════════════
# SCENARIO-SPECIFIC UPDATE FUNCTIONS
# Each called after the relevant scenario runs
# ══════════════════════════════════════════════════════════════════════════

def memory_update_11_linda_complaint(triage, agent_result):
    """Scenario 11 — Linda Okafor third complaint / escalation."""
    update_customer_history("Linda Okafor — Individual", [
        f"Third complaint received {_today()} — venue follow-up, missing resources",
        "Status updated to: ESCALATED — priority review triggered",
        "Escalated to Sarah Chen for personal response",
        "Complaint count now: 3 — automatic escalation threshold reached",
    ])
    update_decision_log(
        event="Inbound complaint — Linda Okafor (third complaint)",
        agent="Customer Service Agent",
        action="Escalated to manager — third complaint threshold reached",
        reason="Policy: 3+ complaints from same customer triggers priority account review",
        status="Escalated to Sarah Chen — awaiting response"
    )
    add_open_task("URGENT: Call Linda Okafor personally — Sarah Chen to handle — third complaint received", "HIGH")


def memory_update_12_dan_vip_booking(triage, agent_result):
    """Scenario 12 — Dan Farrow VIP booking change within 24 hours."""
    update_customer_history("Dan Farrow — Nexus Digital (Annual Partner)", [
        f"Requested last-minute coaching session change {_today()} — approved under VIP policy",
        "Session rescheduled — no fee applied (VIP annual partner exception)",
        "Relationship remains strongly positive",
    ])
    update_decision_log(
        event="Inbound — Dan Farrow requesting booking change within 24 hours",
        agent="Customer Service Agent",
        action="Approved change under VIP annual partner exception — no fee",
        reason="Dan Farrow is VIP annual partner — policy exception applies within 24 hours",
        status="Resolved — session rescheduled"
    )


def memory_update_13_tom_invoice_flag(triage, agent_result):
    """Scenario 13 — Tom Nguyen enquiry with overdue invoice flagged."""
    update_customer_history("Tom Nguyen — Northstar Media", [
        f"Inbound enquiry about Q3 workshops received {_today()}",
        "Invoice INV-2026-047 (£2,960) remains unpaid — flagged again in response",
        "Q3 workshop interest noted — held pending invoice payment",
    ])
    update_decision_log(
        event="Inbound enquiry — Tom Nguyen re: Q3 workshops",
        agent="Customer Service Agent",
        action="Responded to enquiry and included polite payment nudge for INV-2026-047",
        reason="Overdue invoice policy — new bookings flagged until outstanding balance resolved",
        status="Awaiting payment before confirming Q3 interest"
    )
    add_open_task("Chase Tom Nguyen (Northstar Media) — INV-2026-047 £2,960 still unpaid — third contact", "HIGH")


def memory_update_14_rachel_reengaged(triage, agent_result):
    """Scenario 14 — Rachel Drummond cold lead re-engages."""
    update_customer_history("Rachel Drummond — Stormfront Media (Prospect)", [
        f"Re-engaged {_today()} — budget now confirmed for L&D",
        "Status updated: Cold lead → Re-engaged / Warm",
        "Referenced original proposal — ready to move forward",
        "Treat as warm lead from this point — fast follow-up required",
    ])
    update_sales_notes("Stormfront Media", "Rachel Drummond", [
        f"Rachel Drummond re-engaged {_today()} after 5 weeks silence",
        "Budget confirmed — leadership training for 15 people",
        "Status: Cold → Warm — update pipeline immediately",
        "Next action: Refresh proposal and send within 24 hours",
    ])
    update_decision_log(
        event="Inbound — Rachel Drummond re-engaging after 5 weeks silence",
        agent="Sales Agent",
        action="Treated as warm re-engagement — refreshed proposal to be sent",
        reason="Memory shows cold lead — budget now confirmed — different tone required",
        status="Proposal refresh in progress"
    )
    add_open_task("Send refreshed proposal to Rachel Drummond (Stormfront Media) — budget confirmed — within 24hrs", "HIGH")


def memory_update_15_james_upsell(triage, agent_result):
    """Scenario 15 — James Cooper upsell coaching."""
    update_customer_history("James Cooper — Individual", [
        f"Contacted {_today()} — positive feedback on Presentation Skills workshop",
        "Interested in future workshop bookings",
        "Coaching interest confirmed — proactively asked about 1:1 work",
        "Coaching mention included in response — follow up if no reply in 5 days",
    ])
    update_decision_log(
        event="Inbound — James Cooper post-workshop feedback and enquiry",
        agent="Sales Agent",
        action="Acknowledged feedback, suggested next workshop, included coaching information",
        reason="Memory shows prior coaching interest — proactive upsell appropriate",
        status="Coaching brochure sent — awaiting response"
    )
    add_open_task("Follow up James Cooper re: 1:1 coaching interest if no reply by 5 days", "MEDIUM")


def memory_update_16_acme_duplicate(triage, agent_result):
    """Scenario 16 — Duplicate lead from Acme Logistics different contact."""
    update_customer_history("Sarah Miles — Acme Logistics (Prospect)", [
        f"Second contact from Acme Logistics received {_today()} — different person (David Chen, L&D Manager)",
        "Duplicate lead flagged — David Chen unaware of Sarah Miles conversation",
        "Manager alerted — consolidate contacts before responding",
        "Do not send conflicting proposals to same company",
    ])
    update_sales_notes("Acme Logistics", "David Chen / Sarah Miles", [
        f"Duplicate lead received {_today()} — David Chen (L&D Manager) enquired independently",
        "Sarah Miles (HR Director) already in active conversation",
        "ACTION: Consolidate — contact Sarah Miles first before responding to David Chen",
        "Risk: Conflicting proposals if not managed carefully",
    ])
    update_decision_log(
        event="Inbound — David Chen, Acme Logistics enquiry (duplicate)",
        agent="Triage Agent / Sales Agent",
        action="Flagged as duplicate — same company already in active pipeline with Sarah Miles",
        reason="Memory shows Acme Logistics already a warm lead — second contact is new person",
        status="Held — manager to consolidate before responding"
    )
    add_open_task("Consolidate Acme Logistics contacts — Sarah Miles + David Chen — avoid conflicting proposals", "HIGH")


def memory_update_17_fiona_renewal(triage, agent_result):
    """Scenario 17 — Fiona Marsh minor contact triggers renewal flag."""
    update_customer_history("Fiona Marsh — Hartley Legal (Annual Partner)", [
        f"Minor inbound contact {_today()} — requested workshop materials",
        "Annual partnership renewal due 2026-04-01 — flagged in briefing",
        "Materials sent — renewal conversation to be initiated separately",
    ])
    update_decision_log(
        event="Inbound — Fiona Marsh requesting workshop materials",
        agent="Customer Service Agent",
        action="Sent requested materials — renewal flag raised in manager briefing",
        reason="Memory shows renewal due in 5 days — opportune moment to initiate renewal conversation",
        status="Materials sent — renewal call needed urgently"
    )
    add_open_task("URGENT: Call Fiona Marsh (Hartley Legal) — annual renewal due 2026-04-01 — initiate renewal conversation", "HIGH")


def memory_update_18_tom_new_booking(triage, agent_result):
    """Scenario 18 — Tom Nguyen tries to book with overdue invoice."""
    update_customer_history("Tom Nguyen — Northstar Media", [
        f"Attempted to book Leadership Essentials x6 on {_today()}",
        "Booking held — INV-2026-047 (£2,960) still outstanding",
        "Politely informed payment required before new booking confirmed",
        "Third payment-related contact — relationship at risk if not resolved",
    ])
    update_decision_log(
        event="Inbound — Tom Nguyen requesting new workshop booking (6 people)",
        agent="Customer Service Agent",
        action="Held new booking — requested payment of INV-2026-047 first",
        reason="Policy: outstanding invoices must be settled before new bookings confirmed",
        status="Booking on hold — awaiting payment of £2,960"
    )
    add_open_task("Tom Nguyen new booking HELD — payment of INV-2026-047 (£2,960) required first — follow up payment", "HIGH")


# ── Dispatch table — maps scenario key to update function ─────────────────
MEMORY_UPDATES = {
    "11 — Repeat complaint triggers escalation (Linda Okafor)":    memory_update_11_linda_complaint,
    "12 — VIP booking change within 24 hours (Dan Farrow)":        memory_update_12_dan_vip_booking,
    "13 — Overdue invoice flagged mid-conversation (Tom Nguyen)":  memory_update_13_tom_invoice_flag,
    "14 — Cold lead returns with budget confirmed (Rachel Drummond)": memory_update_14_rachel_reengaged,
    "15 — Upsell coaching to returning customer (James Cooper)":   memory_update_15_james_upsell,
    "16 — Duplicate lead same company different person (Acme Logistics)": memory_update_16_acme_duplicate,
    "17 — Renewal reminder triggered by minor contact (Fiona Marsh)": memory_update_17_fiona_renewal,
    "18 — Slow payer tries to book new workshop (Tom Nguyen)":     memory_update_18_tom_new_booking,
}


def run_memory_update(scenario_key: str, triage: dict, agent_result: dict):
    """
    Call the appropriate memory update function for a given scenario.
    Safe to call for any scenario — does nothing if no update defined.
    """
    fn = MEMORY_UPDATES.get(scenario_key)
    if fn:
        try:
            fn(triage, agent_result)
            return True
        except Exception as e:
            print(f"Memory update warning: {e}")
            return False
    return False
