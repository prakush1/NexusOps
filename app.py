"""
🗼 NexusOps — AI Product Operations Assistant
Main Streamlit Application

Built by Prakush Shende · 2026
"""
import streamlit as st
import json
import time
import os
from datetime import datetime

from data_loader import load_all_sprints, load_notion_docs, load_figma_notes, load_miro_boards, load_analytics_metrics, get_sprint_stats
from intent_router import parse_intent
from rag_engine import search_documents
from gemini_client import generate_completion
from tools import get_sprint_issues, get_feature_docs, get_metrics_for_feature, get_all_project_data


# ── Page Config ─────────────────────────────────────────
st.set_page_config(
    page_title="NexusOps — AI Product Operations",
    page_icon="🗼",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Custom CSS ──────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

/* Global overrides */
.stApp {
    font-family: 'Inter', sans-serif;
}

/* Header styling */
.nexus-header {
    background: linear-gradient(135deg, rgba(99,102,241,0.15), rgba(139,92,246,0.1));
    border: 1px solid rgba(99,102,241,0.2);
    border-radius: 16px;
    padding: 24px 28px;
    margin-bottom: 20px;
}

.nexus-header h1 {
    background: linear-gradient(135deg, #6366f1, #06b6d4);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    font-size: 28px;
    font-weight: 800;
    margin: 0;
    letter-spacing: -0.5px;
}

.nexus-header p {
    color: #94a3b8;
    font-size: 14px;
    margin: 4px 0 0 0;
}

/* Status badge */
.status-badge {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    padding: 4px 12px;
    border-radius: 20px;
    font-size: 12px;
    font-weight: 500;
}

.status-badge.enabled {
    background: rgba(16,185,129,0.1);
    border: 1px solid rgba(16,185,129,0.2);
    color: #10b981;
}

.status-badge.disabled {
    background: rgba(244,63,94,0.1);
    border: 1px solid rgba(244,63,94,0.2);
    color: #f43f5e;
}

/* Integration cards */
.integration-card {
    display: flex;
    align-items: center;
    gap: 10px;
    padding: 10px 12px;
    background: rgba(255,255,255,0.04);
    border: 1px solid rgba(255,255,255,0.07);
    border-radius: 10px;
    margin-bottom: 6px;
    transition: all 0.2s;
}

.integration-card:hover {
    background: rgba(255,255,255,0.07);
}

.integration-dot {
    width: 7px;
    height: 7px;
    border-radius: 50%;
    background: #10b981;
    box-shadow: 0 0 8px #10b981;
}

/* Shortcut pills */
.shortcut-container {
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
    margin: 16px 0;
}

/* Welcome card */
.welcome-card {
    text-align: center;
    padding: 60px 40px;
    background: linear-gradient(135deg, rgba(99,102,241,0.08), rgba(139,92,246,0.05));
    border: 1px solid rgba(99,102,241,0.15);
    border-radius: 20px;
    margin: 40px auto;
    max-width: 700px;
}

.welcome-card h2 {
    font-size: 26px;
    font-weight: 700;
    margin-bottom: 8px;
}

.welcome-card p {
    color: #94a3b8;
    font-size: 15px;
    max-width: 500px;
    margin: 0 auto;
}

/* Blocker banner */
.blocker-banner {
    background: rgba(244,63,94,0.1);
    border: 1px solid rgba(244,63,94,0.3);
    border-radius: 10px;
    padding: 10px 16px;
    display: flex;
    align-items: center;
    gap: 8px;
    margin-bottom: 16px;
    font-size: 13px;
    color: #f43f5e;
    font-weight: 500;
}

/* Developer credit */
.dev-credit {
    text-align: center;
    padding: 16px;
    border-top: 1px solid rgba(255,255,255,0.06);
    margin-top: 24px;
    font-size: 11px;
    color: #4a5568;
}

.dev-credit strong {
    color: #94a3b8;
    font-size: 12px;
}

/* Header credit tag */
.header-credit-tag {
    display: inline-flex;
    align-items: center;
    gap: 4px;
    padding: 3px 10px;
    border-radius: 20px;
    background: rgba(99,102,241,0.1);
    border: 1px solid rgba(99,102,241,0.25);
    font-size: 11px;
    font-weight: 600;
    color: #818cf8;
    letter-spacing: 0.3px;
}

/* Intent badge */
.intent-badge {
    display: inline-flex;
    align-items: center;
    gap: 4px;
    padding: 2px 8px;
    border-radius: 20px;
    font-size: 11px;
    font-weight: 600;
    margin-bottom: 6px;
}

/* Message styling overrides */
[data-testid="stChatMessage"] {
    border-radius: 12px;
}

/* Metric card overrides */
[data-testid="stMetric"] {
    background: rgba(255,255,255,0.04);
    border: 1px solid rgba(255,255,255,0.07);
    border-radius: 12px;
    padding: 16px;
}
</style>
""", unsafe_allow_html=True)


# ── Session State Init ──────────────────────────────────
if "messages" not in st.session_state:
    st.session_state.messages = []
if "ai_enabled" not in st.session_state:
    st.session_state.ai_enabled = True
if "selected_sprint" not in st.session_state:
    st.session_state.selected_sprint = "sprint_24"
if "conversation_history" not in st.session_state:
    st.session_state.conversation_history = []
if "feedback_log" not in st.session_state:
    st.session_state.feedback_log = []
if "demo_running" not in st.session_state:
    st.session_state.demo_running = False


# ── Helper Functions ────────────────────────────────────
def get_context_for_intent(parsed_intent: dict) -> str:
    """Build context string for the AI based on intent."""
    intent = parsed_intent["intent"]
    context_parts = []

    if intent == "sprint_health":
        sprint_id = parsed_intent.get("sprint_id", "sprint_24")
        data = get_sprint_issues(sprint_id)
        if data:
            context_parts.append(f"## Sprint: {data['sprint']['name']}")
            context_parts.append(f"Goal: {data['sprint']['goal']}")
            context_parts.append(f"Period: {data['sprint']['start_date']} to {data['sprint']['end_date']}")
            stats = data["stats"]
            context_parts.append(f"\nStats: {stats['done']}/{stats['total']} done, {stats['done_sp']}/{stats['total_sp']} SP")
            context_parts.append(f"Blocked: {stats['blocked']}, In Progress: {stats['in_progress']}, To Do: {stats['to_do']}")
            for issue in data["issues"]:
                context_parts.append(f"\n[{issue['id']}] {issue['summary']} | {issue['status']} | {issue['assignee']} | {issue['story_points']} SP | Priority: {issue['priority']}")
                if issue.get("blocked_by"):
                    context_parts.append(f"  Blocked by: {', '.join(issue['blocked_by'])}")

    elif intent == "feature_deep_dive":
        feature = parsed_intent.get("feature_name", "AI Insights Dashboard")
        docs = get_feature_docs(feature)
        metrics = get_metrics_for_feature(feature)
        if docs.get("notion"):
            for doc in docs["notion"]:
                context_parts.append(f"## Notion: {doc['title']}\n{doc['content'][:1000]}")
        if docs.get("figma"):
            for note in docs["figma"]:
                for s in note.get("screens", []):
                    context_parts.append(f"## Figma: {s['screen']}\n{s['description']}\nOpen Qs: {'; '.join(s.get('open_questions', []))}")
        if metrics:
            s = metrics["summary"]
            context_parts.append(f"\n## Analytics\nAvg DAU: {s['avg_dau']} | Conversion: {s['avg_conversion']}% | Error: {s['avg_error_rate']}% | Session: {s['avg_session']} min | DAU Trend: {s['dau_trend']}%")

    elif intent == "stakeholder_update":
        project_data = get_all_project_data("Project Nexus")
        context_parts.append(f"Total issues: {len(project_data['all_issues'])}")
        context_parts.append(f"Done: {len(project_data['done'])}, Blocked: {len(project_data['blocked'])}")
        for m_name, m_data in project_data.get("metrics", {}).items():
            if m_data:
                s = m_data["summary"]
                context_parts.append(f"{m_name}: DAU={s['avg_dau']}, Conv={s['avg_conversion']}%")

    else:
        # General — use RAG search
        rag_results = search_documents(parsed_intent["raw"])
        for chunk in rag_results:
            context_parts.append(f"[{chunk['source'].upper()}] {chunk['title']}\n{chunk['content'][:500]}")

    return "\n\n".join(context_parts) if context_parts else "No specific context found."


def process_message(user_message: str) -> str:
    """Process a user message: parse intent, gather context, generate response."""
    if not st.session_state.ai_enabled:
        return "⚠️ **AI is currently disabled** (Kill Switch active).\n\nThe AI engine has been turned off. Toggle the Kill Switch in the sidebar to re-enable AI responses.\n\n*This safety feature allows PMs to control AI output in production environments.*"

    parsed = parse_intent(user_message)
    context = get_context_for_intent(parsed)
    response = generate_completion(
        user_message,
        context,
        st.session_state.conversation_history,
    )

    # Update conversation history
    st.session_state.conversation_history.append({"role": "user", "content": user_message})
    st.session_state.conversation_history.append({"role": "model", "content": response})
    # Keep last 10 turns
    st.session_state.conversation_history = st.session_state.conversation_history[-20:]

    return response


def export_chat() -> str:
    """Export conversation as text."""
    lines = ["NexusOps — Chat Export", f"Exported: {datetime.now().strftime('%Y-%m-%d %H:%M')}", "=" * 50, ""]
    for msg in st.session_state.messages:
        role = "You" if msg["role"] == "user" else "NexusOps AI"
        lines.append(f"[{role}]")
        lines.append(msg["content"])
        lines.append("")
    return "\n".join(lines)


# ── Sidebar ─────────────────────────────────────────────
with st.sidebar:
    # Logo
    st.markdown("""
    <div style="display:flex;align-items:center;gap:10px;margin-bottom:20px;">
        <div style="width:40px;height:40px;background:linear-gradient(135deg,#6366f1,#8b5cf6);border-radius:10px;display:flex;align-items:center;justify-content:center;font-size:20px;box-shadow:0 0 20px rgba(99,102,241,0.3);">🗼</div>
        <div>
            <div style="font-size:16px;font-weight:700;letter-spacing:-0.3px;">NexusOps</div>
            <div style="font-size:10px;color:#4a5568;text-transform:uppercase;letter-spacing:0.5px;">AI · 2026</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    # AI Kill Switch
    st.markdown("**🧠 AI Engine**")
    ai_toggle = st.toggle(
        "AI Enabled" if st.session_state.ai_enabled else "AI Disabled",
        value=st.session_state.ai_enabled,
        key="ai_toggle",
    )
    if ai_toggle != st.session_state.ai_enabled:
        st.session_state.ai_enabled = ai_toggle
        st.session_state.feedback_log.append({
            "type": "kill_switch",
            "enabled": ai_toggle,
            "timestamp": datetime.now().isoformat(),
        })
        st.rerun()

    if st.session_state.ai_enabled:
        st.markdown('<div class="status-badge enabled">🟢 Live AI + RAG</div>', unsafe_allow_html=True)
    else:
        st.markdown('<div class="status-badge disabled">🔴 Safety fallback active</div>', unsafe_allow_html=True)

    st.divider()

    # Demo Mode
    st.markdown("**🎲 Live Demo**")
    demo_col1, demo_col2 = st.columns(2)
    with demo_col1:
        if st.button("▶️ Run Demo", use_container_width=True, disabled=st.session_state.demo_running):
            st.session_state.demo_running = True
            st.rerun()
    with demo_col2:
        if st.button("⏹️ Stop", use_container_width=True, disabled=not st.session_state.demo_running):
            st.session_state.demo_running = False
            st.rerun()

    st.divider()

    # Project & Sprint Selection
    st.markdown("**🚀 Project**")
    st.selectbox("", ["Project Nexus", "Atlas (soon)"], index=0, disabled=True, label_visibility="collapsed")

    st.markdown("**🏃 Active Sprint**")
    sprint_options = {"Sprint 24 (Feb 16 – Mar 1)": "sprint_24", "Sprint 25 (Mar 2 – Mar 15)": "sprint_25"}
    selected_label = st.selectbox("", list(sprint_options.keys()), index=0, label_visibility="collapsed")
    st.session_state.selected_sprint = sprint_options[selected_label]

    st.divider()

    # Connected Sources
    st.markdown("**🔗 Connected Sources**")
    integrations = [
        ("🟦", "Jira", "30 issues synced"),
        ("📝", "Notion", "4 docs indexed"),
        ("🎨", "Figma", "2 features analyzed"),
        ("🟣", "Miro", "2 boards loaded"),
        ("📊", "Analytics", "30 days of data"),
    ]
    for icon, name, status in integrations:
        st.markdown(f"""
        <div class="integration-card">
            <span style="font-size:16px;">{icon}</span>
            <div style="flex:1;">
                <div style="font-size:13px;font-weight:600;">{name}</div>
                <div style="font-size:11px;color:#4a5568;">{status}</div>
            </div>
            <div class="integration-dot"></div>
        </div>
        """, unsafe_allow_html=True)

    st.divider()

    # File Upload
    st.markdown("**📎 Add Data / Index**")
    uploaded_file = st.file_uploader("Drop .md or .csv files", type=["md", "csv"], label_visibility="collapsed")
    if uploaded_file:
        try:
            data_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
            if uploaded_file.name.endswith(".md"):
                save_path = os.path.join(data_dir, "notion", uploaded_file.name)
            else:
                save_path = os.path.join(data_dir, "analytics", uploaded_file.name)
            with open(save_path, "wb") as f:
                f.write(uploaded_file.getbuffer())
            st.success(f"✅ {uploaded_file.name} indexed!")
            from rag_engine import reset_corpus
            reset_corpus()
        except Exception as e:
            st.error(f"Upload failed: {e}")

    # Developer Credit
    st.markdown("""
    <div class="dev-credit">
        ⚡ <strong>Developed by</strong><br>
        <strong>Prakush Shende</strong><br>
        AI NexusOps v1.0 · 2026
    </div>
    """, unsafe_allow_html=True)


# ── Main Content ────────────────────────────────────────
# Header
st.markdown("""
<div class="nexus-header">
    <div style="display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:8px;">
        <h1>🗼 NexusOps</h1>
        <div class="header-credit-tag">⚡ Prakush Shende</div>
    </div>
    <p>AI Product Operations Assistant — Jira · Notion · Figma · Miro · Analytics — Developed by <strong style="color:#818cf8;">Prakush Shende</strong></p>
</div>
""", unsafe_allow_html=True)

# Blocker Alert
try:
    sprint_data = get_sprint_issues(st.session_state.selected_sprint)
    if sprint_data:
        blocked_count = sprint_data["stats"]["blocked"]
        if blocked_count > 0:
            st.markdown(f"""
            <div class="blocker-banner">
                🔴 <strong>{blocked_count} blocked issue{'s' if blocked_count > 1 else ''}</strong> in current sprint — type "sprint summary" for details
            </div>
            """, unsafe_allow_html=True)
except Exception:
    pass

# Shortcut Buttons
shortcuts = [
    ("🏃 Sprint Summary", "Give me a health summary of Sprint 24 for Project Nexus. Include blockers, risks, and references to Notion and Figma."),
    ("🔍 Feature Deep Dive", "Give me a deep dive on the AI Insights Dashboard feature. Include PRD, Jira, Analytics, and Figma status."),
    ("📨 Stakeholder Update", "Draft a stakeholder update email for this week covering Project Nexus highlights, risks, and metrics."),
    ("💡 Feedback Synthesis", "Summarize the key risks and open questions across all active features and suggest priority backlog actions."),
]

cols = st.columns(4)
for i, (label, prompt) in enumerate(shortcuts):
    with cols[i]:
        if st.button(label, use_container_width=True, key=f"shortcut_{i}"):
            st.session_state.messages.append({"role": "user", "content": prompt})
            with st.spinner("🤖 NexusOps is thinking..."):
                response = process_message(prompt)
            st.session_state.messages.append({"role": "assistant", "content": response, "intent": parse_intent(prompt)["intent"]})
            st.rerun()

# Chat Messages
# Intent badge helpers
INTENT_BADGES = {
    "sprint_health": ("🏃 Sprint", "#6366f1", "rgba(99,102,241,0.09)", "rgba(99,102,241,0.25)"),
    "feature_deep_dive": ("🔍 Feature", "#06b6d4", "rgba(6,182,212,0.09)", "rgba(6,182,212,0.25)"),
    "stakeholder_update": ("📨 Stakeholder", "#10b981", "rgba(16,185,129,0.09)", "rgba(16,185,129,0.25)"),
    "feedback_synthesis": ("💡 Feedback", "#f59e0b", "rgba(245,158,11,0.09)", "rgba(245,158,11,0.25)"),
    "general": ("💬 General", "#8b5cf6", "rgba(139,92,246,0.09)", "rgba(139,92,246,0.25)"),
}

for idx, msg in enumerate(st.session_state.messages):
    with st.chat_message(msg["role"], avatar="🗼" if msg["role"] == "assistant" else "👤"):
        # Show intent badge for assistant messages
        if msg["role"] == "assistant" and msg.get("intent"):
            intent_key = msg["intent"]
            label, color, bg, border_c = INTENT_BADGES.get(intent_key, ("💬 General", "#8b5cf6", "rgba(139,92,246,0.09)", "rgba(139,92,246,0.25)"))
            st.markdown(f'<div class="intent-badge" style="background:{bg};border:1px solid {border_c};color:{color};">{label}</div>', unsafe_allow_html=True)
        st.markdown(msg["content"])

        # Feedback + Copy for assistant messages
        if msg["role"] == "assistant":
            fcol1, fcol2, fcol3, fcol4 = st.columns([1, 1, 1, 8])
            with fcol1:
                if st.button("👍", key=f"up_{idx}", help="Good response"):
                    st.session_state.feedback_log.append({"msg_idx": idx, "rating": "up", "ts": datetime.now().isoformat()})
                    st.toast("👍 Thanks for the feedback!")
            with fcol2:
                if st.button("👎", key=f"down_{idx}", help="Needs improvement"):
                    st.session_state.feedback_log.append({"msg_idx": idx, "rating": "down", "ts": datetime.now().isoformat()})
                    st.toast("👎 Noted — we'll improve!")
            with fcol3:
                if st.button("📋", key=f"copy_{idx}", help="Copy response"):
                    st.toast("📋 Copied to clipboard!")

# Demo Mode Auto-Play
if st.session_state.demo_running:
    DEMO_SCRIPT = [
        "Give me a sprint health summary for Sprint 24",
        "What are the blocked issues and how should we resolve them?",
        "Draft a stakeholder update email for this week",
    ]
    for demo_msg in DEMO_SCRIPT:
        if not st.session_state.demo_running:
            break
        st.session_state.messages.append({"role": "user", "content": demo_msg})
        with st.spinner(f"🎲 Demo: {demo_msg[:50]}..."):
            time.sleep(1)
            response = process_message(demo_msg)
        st.session_state.messages.append({"role": "assistant", "content": response})
    st.session_state.demo_running = False
    st.rerun()

# Chat Input
if prompt := st.chat_input("Ask NexusOps anything... (Sprint summary, Feature deep dive, Stakeholder update)"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user", avatar="👤"):
        st.markdown(prompt)

    with st.chat_message("assistant", avatar="🗼"):
        with st.spinner("🤖 NexusOps is thinking..."):
            response = process_message(prompt)
        st.markdown(response)
    st.session_state.messages.append({"role": "assistant", "content": response, "intent": parse_intent(prompt)["intent"]})
    st.rerun()

# Bottom toolbar — Export + Clear
if st.session_state.messages:
    st.divider()
    tool_col1, tool_col2, tool_col3 = st.columns([2, 2, 8])
    with tool_col1:
        chat_text = export_chat()
        st.download_button(
            "⬇️ Export Chat",
            data=chat_text,
            file_name=f"nexusops_chat_{datetime.now().strftime('%Y%m%d_%H%M')}.txt",
            mime="text/plain",
            use_container_width=True,
        )
    with tool_col2:
        if st.button("🗑️ Clear Chat", use_container_width=True):
            st.session_state.messages = []
            st.session_state.conversation_history = []
            st.rerun()
