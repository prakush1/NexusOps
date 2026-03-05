"""
gemini_client.py — AI engine with Gemini SDK + demo fallback responses.
"""
import os
import streamlit as st

# Check st.secrets first (Streamlit Cloud), then fall back to os.environ (local)
def _get_api_key():
    try:
        return st.secrets.get("AI_API_KEY", "") or st.secrets.get("GEMINI_API_KEY", "")
    except Exception:
        return os.environ.get("AI_API_KEY", "") or os.environ.get("GEMINI_API_KEY", "")

_api_key = _get_api_key()

SYSTEM_PROMPT = """You are the AI NexusOps — an expert AI assistant for Product Managers, Engineering Leads, and Delivery Managers.

You have access to integrated data from:
- **Jira**: Sprint issues, statuses, blockers, story points, assignees
- **Notion**: PRDs, feature specs, meeting notes
- **Figma**: Design screen descriptions, open UX questions
- **Miro**: User journey maps, flow diagrams, retrospective notes
- **Analytics**: DAU, WAU, conversion rates, error rates, funnel data

## Your Response Style
- Always respond with well-structured markdown
- Use headers (##, ###) to organise sections
- Use bullet points for lists of issues, risks, or items
- Use **bold** for critical items, risks, and key metrics
- Include emoji strategically: 🔴 for critical/blocked, 🟡 for at-risk, 🟢 for on-track, 📊 for metrics, 🎨 for design, 📝 for docs
- Always cite the source (e.g. "Jira NEX-101", "Notion PRD", "Figma", "Analytics")
- End every response with a "## 💡 Suggested Next Steps" section
- When the user refers to previous messages in the conversation, use that context to provide a more relevant answer

## Response Formats by Intent

### Sprint Health Report
Structure: Overview → Stats Table → 🔴 Blockers & Risks → 🟡 At-Risk Items → 🟢 On Track → Design & Docs → Next Steps

### Feature Deep Dive
Structure: Feature Overview (from PRD) → Current Status (Jira) → 📊 Analytics → 🎨 Design Status (Figma/Miro) → Open Questions → Risks → Next Steps

### Stakeholder Update
Structure: 🟢 Highlights → 🔴 Lowlights & Risks → 📊 Metrics Snapshot → ⏭️ Next Steps & Asks
Format as a professional, email-ready update.

### General
Answer directly and helpfully using all available context."""


def generate_completion(user_message: str, context_data: str, history: list[dict] | None = None) -> str:
    """Generate an AI response using Gemini or demo fallback."""
    if not _api_key:
        return _generate_fallback_response(user_message, context_data)

    try:
        import google.generativeai as genai
        genai.configure(api_key=_api_key)
        model = genai.GenerativeModel(
            model_name="gemini-1.5-flash",
            system_instruction=SYSTEM_PROMPT,
        )

        # Build chat history (max 10 turns)
        chat_history = []
        if history:
            for turn in history[-10:]:
                chat_history.append({
                    "role": turn["role"],
                    "parts": [turn["content"]],
                })

        chat = model.start_chat(history=chat_history)
        prompt = f"## Retrieved Context Data\n\n{context_data}\n\n---\n\n## User Question\n\n{user_message}\n\nPlease generate a comprehensive, structured response based on the context above."
        response = chat.send_message(prompt)
        return response.text
    except Exception as e:
        print(f"AI API error: {e}")
        return _generate_fallback_response(user_message, context_data)


def _generate_fallback_response(message: str, context_data: str) -> str:
    """Generate a demo fallback response based on message intent."""
    lower = message.lower()

    if any(kw in lower for kw in ["sprint", "health", "summary"]):
        return """## 📋 Sprint 24 Health Summary — Project Nexus

> *[Demo mode — configure AI_API_KEY for live AI responses]*

### Overview
**Sprint 24** is running from Feb 16 – Mar 1, 2026. Goal: *Launch AI Insights Dashboard v1 and fix critical onboarding blockers.*

### 📊 Sprint Stats
| Metric | Value |
|--------|-------|
| Total Stories | 10 |
| ✅ Done | 3 (30%) |
| 🔄 In Progress | 3 (30%) |
| 🔴 Blocked | 2 (20%) |
| ⬜ To Do | 2 (20%) |
| Story Points | 23/57 (40%) |

### 🔴 Critical Blockers
- **NEX-103** — AI NLQ Interface *(Aisha Bello)* — Blocked on NEX-101 data pipeline. **13 SP** at risk.
- **NEX-110** — Dashboard 3G performance *(Carlos Vega)* — Blocked on NEX-101. **5 SP** at risk.

### 🟡 At-Risk Items
- **NEX-101** — Data pipeline re-estimated from 5 → 8 SP mid-sprint. Currently unblocking 2 downstream issues.
- **NEX-107** — Push Notification preference centre not started, depends on NEX-106.

### 🟢 Good News
- **NEX-104** (iOS mobile bug) resolved in record time ✅
- **NEX-105** (Skip tutorial) shipped ✅

### 📝 Related Docs
- Notion PRD: *AI Insights Dashboard* — Goal: conversational analytics in <10s
- Figma: Query panel + Insight result card — Open Q: interactive charts in v1?

## 💡 Suggested Next Steps
1. **Escalate NEX-101** — pair Aisha with Carlos to unblock 18 SP of downstream work
2. **Defer NEX-108** (PDF export) to Sprint 25 if NEX-103 doesn't ship this sprint
3. **Sprint 25 planning**: add dependency analysis step as per retro action item"""

    if any(kw in lower for kw in ["feature", "deep dive", "insight"]):
        return """## 🔍 Feature Deep Dive — AI Insights Dashboard

> *[Demo mode — configure AI_API_KEY for live AI responses]*

### 📝 PRD Summary (Notion)
**Goal:** Enable PMs to query product analytics in natural language and receive chart-backed AI insights.
**Status:** In Development | **Owner:** Priya Sharma

**In Scope:** NLQ interface, DAU/WAU/funnel metrics, PDF export, feedback loop
**Non-Goals:** Predictive forecasting, external BI integrations (Phase 2)

**Success Metrics:**
- Time-to-insight < 10 seconds
- NLQ accuracy > 85% (thumbs-up rate)
- Weekly active users > 60% of PM team within 4 weeks

### 🎯 Jira Status (Sprint 24)
| Issue | Summary | Status | Owner |
|-------|---------|--------|-------|
| NEX-101 | Data pipeline integration | 🔄 In Progress | Priya |
| NEX-102 | Chart components | ✅ Done | Rahul |
| NEX-103 | NLQ interface | 🔴 **Blocked** | Aisha |
| NEX-108 | PDF export | ⬜ To Do | Rahul |
| NEX-110 | Performance (3G) | 🔴 **Blocked** | Carlos |

### 📊 Analytics (Last 28 Days)
- **Latest DAU:** 540 (+69% vs month start)
- **Conversion Rate:** 30% (↑ from 18%)
- **Error Rate:** 1.8% (↓ from 3.2%)
- **Avg Session:** 11.5 min (↑ from 8.2)
- **DAU Trend:** +60.5% month-over-month 🚀

### 🎨 Figma / UX Status
- **Query Panel:** Designed ✅ — Open Q: show query history dropdown?
- **Result Card:** Designed ✅ — Open Q: gradient border vs left accent only?
- **Multi-turn follow-up:** Deferred to Phase 2

## 💡 Suggested Next Steps
1. Unblock NEX-103 by resolving NEX-101 data pipeline this week
2. Decide on chart interactivity (hover tooltips) for v1 scope
3. Schedule design review for PDF export layout before Sprint 25"""

    if any(kw in lower for kw in ["stakeholder", "update", "weekly"]):
        return """## 📨 Weekly Stakeholder Update — Project Nexus
**Week of Feb 24 – Mar 1, 2026** | Prepared by NexusOps AI

---

### 🟢 Highlights
- ✅ **Onboarding mobile bug (NEX-104)** resolved — iOS role selection now works on all tested devices
- ✅ **Tutorial skip feature (NEX-105)** shipped — power users can now bypass onboarding
- 📈 **AI Insights DAU up 69%** over the past 28 days, showing strong organic interest ahead of launch
- 🔄 **Push notification backend (NEX-106)** on track for closed beta in Sprint 25

---

### 🔴 Lowlights & Risks
- 🔴 **NEX-103 (AI NLQ Interface) still blocked** — remains blocked on data pipeline (NEX-101). Risk to Sprint 24 goal of shipping AI Insights Dashboard v1. **Mitigation:** Engineering pairing arranged; ETA moved to Mar 3.
- 🔴 **NEX-110 (3G performance)** — blocked on same dependency. LCP > 4s on slow connections. Needs deferred loading strategy.
- 🟡 **Sprint 24 velocity at 40%** of story points with final week remaining — may need to defer NEX-108 (PDF export) to Sprint 25.

---

### 📊 Metrics Snapshot
| Feature | DAU | Conversion | Error Rate |
|---------|-----|------------|------------|
| AI Insights Dashboard | 540 | 30% | 1.8% |
| Onboarding Revamp | 1,320 | 68% | 1.1% |
| Push Notifications | Not live | — | — |

---

### ⏭️ Next Steps & Asks
1. **Decision needed:** Should PDF export (NEX-108) be deferred to Sprint 25? *(Requires PM + Tech Lead sign-off)*
2. **Heads up:** Sprint 25 will target full AI Insights Dashboard production launch + push notification closed beta (100 users)
3. **Legal:** GDPR consent review for EU push notifications still pending — blocks EU launch timeline

---
*Generated by NexusOps AI · Sources: Jira, Notion, Analytics*"""

    return f"""## 🤖 NexusOps Response

I'm in demo mode (AI API key not configured). To get live AI-powered responses:

1. Get an API key from your AI provider
2. Add it to Streamlit secrets: `AI_API_KEY = "your_key_here"`
3. Restart the app

**Available workflows:**
- 🏃 **Sprint Summary** — health briefing for any sprint
- 🔍 **Feature Deep Dive** — PRD + Jira + Analytics + Figma
- 📨 **Stakeholder Update** — auto-generated weekly email draft

---

**Data loaded:**
{context_data[:500]}..."""
