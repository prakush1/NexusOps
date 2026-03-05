"""
intent_router.py — Classify user messages into intents.
"""
import re

SPRINT_KEYWORDS = ["sprint", "health", "summary", "blocked", "velocity", "tickets", "stories", "progress", "status"]
FEATURE_KEYWORDS = ["feature", "deep dive", "deep-dive", "prd", "design", "epic", "requirements", "spec", "analytics", "metrics", "usage", "insights dashboard", "onboarding", "push notification"]
STAKEHOLDER_KEYWORDS = ["stakeholder", "update", "email", "weekly", "report", "draft", "executive", "communicate", "highlights", "lowlights"]
FEEDBACK_KEYWORDS = ["feedback", "user feedback", "nps", "survey", "requests", "backlog", "ideas", "suggestion", "complaint"]


def _match_keywords(msg: str, keywords: list[str]) -> int:
    lower = msg.lower()
    return sum(1 for k in keywords if k in lower)


def _extract_sprint_id(msg: str) -> str:
    m = re.search(r"sprint[\s_]?(\d+)", msg, re.IGNORECASE)
    if m:
        return f"sprint_{m.group(1)}"
    return "sprint_24"


def _extract_feature_name(msg: str) -> str:
    lower = msg.lower()
    if "ai insights" in lower or "insights dashboard" in lower:
        return "AI Insights Dashboard"
    if "onboarding" in lower:
        return "Onboarding Revamp"
    if "push notification" in lower or "push notif" in lower:
        return "Mobile Push Notifications"
    quoted = re.search(r"""['"]([^'"]+)['"]""", msg)
    if quoted:
        return quoted.group(1)
    return ""


def parse_intent(message: str) -> dict:
    """Parse a user message and return intent + extracted entities."""
    scores = [
        ("sprint_health", _match_keywords(message, SPRINT_KEYWORDS)),
        ("feature_deep_dive", _match_keywords(message, FEATURE_KEYWORDS)),
        ("stakeholder_update", _match_keywords(message, STAKEHOLDER_KEYWORDS)),
        ("feedback_synthesis", _match_keywords(message, FEEDBACK_KEYWORDS)),
    ]
    scores.sort(key=lambda x: x[1], reverse=True)
    top_intent = scores[0][0] if scores[0][1] > 0 else "general"

    return {
        "intent": top_intent,
        "sprint_id": _extract_sprint_id(message) if top_intent == "sprint_health" else None,
        "feature_name": _extract_feature_name(message) if top_intent == "feature_deep_dive" else None,
        "project_name": "Project Nexus",
        "raw": message,
    }
