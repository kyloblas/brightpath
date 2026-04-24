"""
BrightPath Training — Scenario Definitions
------------------------------------------
All scenarios in one place. Imported by app.py and orchestrator.py.
Original 10 scenarios + 8 memory-dependent scenarios.
"""

SCENARIOS = {

    # ══════════════════════════════════════════════════
    # ORIGINAL 10 SCENARIOS
    # ══════════════════════════════════════════════════

    "1 — New sales lead":
        "Hi, we're looking for leadership training for 30 managers in May. Can you send pricing? "
        "We're comparing a few providers. — Marcus, Operations Director, Pinnacle Group",

    "2 — Customer booking change":
        "Hi, I need to move my workshop booking from April to June. I'm booked onto the 8th April "
        "Presentation Skills session. Thanks, James Cooper",

    "3 — Angry customer complaint":
        "This is absolutely unacceptable. I attended your Managing People workshop last month and "
        "the trainer was unprepared and the materials were out of date. I want a full refund and "
        "an explanation. — Linda Okafor",

    "4 — VIP upsell (Nexus Digital)":
        "Hi, it's Dan from Nexus Digital. We're really happy with the partnership so far. "
        "Any chance we could add some 1:1 coaching for three of our senior managers this quarter?",

    "5 — Duplicate/returning lead (Acme Logistics)":
        "Hello, I'm reaching out from Acme Logistics. We're interested in corporate training for "
        "our management team — about 25 people. Can you send information? — Sarah Miles, HR Director",

    "6 — Multi-request email (Tom Nguyen)":
        "Hi, I need to change my booking for next week AND can you resend my invoice as I can't "
        "find it AND also — are you planning any resilience workshops this year? Thanks, Tom Nguyen",

    "7 — Cold lead re-engagement (Rachel Drummond)":
        "Hi there, Rachel Drummond from Stormfront Media. We spoke a couple of months ago about "
        "leadership training. We've finally got budget confirmed. Are you still running programmes?",

    "8 — Competitor price challenge":
        "We've been comparing training providers and Leadership Lab is offering the same course "
        "for 20% less. Can you match that price for our team of 15?",

    "9 — Refund — policy edge case (Greg Walsh)":
        "Hi, I booked the April workshop last month but unfortunately I've just been made redundant "
        "and can no longer afford it. I know it might be outside your cancellation window but is "
        "there any flexibility? — Greg Walsh",

    "10 — Manager daily briefing":
        "Show me a summary of everything open and urgent today. What needs my attention?",

    # ══════════════════════════════════════════════════
    # 8 MEMORY-DEPENDENT SCENARIOS
    # ══════════════════════════════════════════════════

    "11 — Repeat complaint triggers escalation (Linda Okafor)":
        "I am writing to complain again about BrightPath Training. The follow-up support after "
        "the Managing People workshop has been non-existent. I was promised resources and a "
        "discount and neither has materialised. This is my third time raising an issue and I am "
        "now considering leaving a public review. — Linda Okafor",

    "12 — VIP booking change within 24 hours (Dan Farrow)":
        "Hi, Dan Farrow here from Nexus Digital. Really sorry about this but I need to move "
        "tomorrow's coaching session for our senior managers — something urgent has come up "
        "internally. Can we push it by a week? Apologies for the short notice.",

    "13 — Overdue invoice flagged mid-conversation (Tom Nguyen)":
        "Hi, just wanted to check — are you running any new workshops on communication skills "
        "in Q3? We'd potentially like to book another session for our team. "
        "Let me know what's available. Thanks, Tom Nguyen, Northstar Media",

    "14 — Cold lead returns with budget confirmed (Rachel Drummond)":
        "Hello, it's Rachel Drummond from Stormfront Media. I know it's been a while since we "
        "were last in touch — apologies for going quiet. We've now had our budget approved for "
        "L&D this year and leadership training is a priority. Is the proposal you sent still "
        "valid? We're ready to move forward.",

    "15 — Upsell coaching to returning customer (James Cooper)":
        "Hi, I really enjoyed the Presentation Skills workshop last week — it was exactly what "
        "I needed. I'd like to book onto another session later in the year. Also wondering if "
        "you do any one-to-one work? — James Cooper",

    "16 — Duplicate lead same company different person (Acme Logistics)":
        "Hello, I'm getting in touch regarding leadership training for our management team at "
        "Acme Logistics. We have around 25 managers who would benefit from development. "
        "Could you send over some information on your corporate packages? "
        "— David Chen, Learning & Development Manager, Acme Logistics",

    "17 — Renewal reminder triggered by minor contact (Fiona Marsh)":
        "Hi there, Fiona Marsh from Hartley Legal. Quick question — do you have any materials "
        "from last year's Communication & Influence session? One of our partners has asked "
        "for a copy. Thanks so much.",

    "18 — Slow payer tries to book new workshop (Tom Nguyen)":
        "Hi, Tom Nguyen here from Northstar Media. We'd like to book places on your next "
        "Leadership Essentials workshop — probably 6 people. Can you send over availability "
        "and a booking form? Thanks",

    "— Custom message —": "",
}


# Labels for display (strips the number prefix for cleaner UI if needed)
SCENARIO_GROUPS = {
    "Original Scenarios": [str(i) for i in range(1, 11)],
    "Memory-Dependent Scenarios": [str(i) for i in range(11, 19)],
}
