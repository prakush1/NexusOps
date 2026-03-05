"""
🧭 NexusOps — New User Guide
Interactive onboarding guide for NexusOps AI Product Operations Assistant

Built by Prakush Shende · 2026
"""
import streamlit as st

st.set_page_config(
    page_title="NexusOps — User Guide",
    page_icon="🧭",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ── Custom CSS ──────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

.stApp {
    font-family: 'Inter', sans-serif;
}

.guide-container {
    max-width: 860px;
    margin: 0 auto;
    padding: 20px;
}

.guide-header {
    background: linear-gradient(135deg, rgba(99,102,241,0.15), rgba(139,92,246,0.1));
    border: 1px solid rgba(99,102,241,0.2);
    border-radius: 16px;
    padding: 24px 28px;
    margin-bottom: 24px;
}

.guide-header h1 {
    background: linear-gradient(135deg, #6366f1, #06b6d4);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    font-size: 28px;
    font-weight: 800;
    margin: 0;
}

.guide-header p {
    color: #94a3b8;
    font-size: 14px;
    margin: 4px 0 0 0;
}

.guide-callout {
    display: flex;
    gap: 12px;
    padding: 14px 16px;
    border-radius: 12px;
    margin: 12px 0;
}

.guide-callout.info {
    background: rgba(99,102,241,0.06);
    border: 1px solid rgba(99,102,241,0.15);
}

.guide-callout.tip {
    background: rgba(16,185,129,0.06);
    border: 1px solid rgba(16,185,129,0.15);
}

.guide-action-item {
    display: flex;
    align-items: flex-start;
    gap: 12px;
    padding: 12px 14px;
    background: rgba(255,255,255,0.03);
    border: 1px solid rgba(255,255,255,0.07);
    border-radius: 10px;
    margin: 8px 0;
}

.guide-action-idx {
    min-width: 24px;
    height: 24px;
    display: flex;
    align-items: center;
    justify-content: center;
    border-radius: 50%;
    background: rgba(99,102,241,0.1);
    border: 1px solid rgba(99,102,241,0.25);
    color: #818cf8;
    font-size: 12px;
    font-weight: 700;
    flex-shrink: 0;
}

.guide-section-title {
    font-size: 22px;
    font-weight: 700;
    margin-bottom: 4px;
}

.guide-section-sub {
    color: #94a3b8;
    font-size: 14px;
    margin-bottom: 16px;
}

/* Integration card for guide */
.guide-intg-card {
    display: flex;
    gap: 12px;
    padding: 12px 14px;
    background: rgba(255,255,255,0.03);
    border: 1px solid rgba(255,255,255,0.07);
    border-radius: 10px;
    margin: 8px 0;
}

/* UI Mock styling */
.ui-mock {
    display: flex;
    gap: 4px;
    height: 200px;
    background: rgba(0,0,0,0.3);
    border-radius: 8px;
    overflow: hidden;
    padding: 8px;
}

.ui-mock-sidebar {
    width: 22%;
    background: rgba(255,255,255,0.03);
    border-radius: 6px;
    padding: 8px;
    font-size: 9px;
    display: flex;
    flex-direction: column;
    gap: 4px;
}

.ui-mock-main {
    flex: 1;
    background: rgba(255,255,255,0.02);
    border-radius: 6px;
    padding: 8px;
    display: flex;
    flex-direction: column;
    gap: 6px;
}

.ui-mock-right {
    width: 22%;
    background: rgba(255,255,255,0.03);
    border-radius: 6px;
    padding: 8px;
    font-size: 9px;
}

.ui-mock-label {
    font-size: 8px;
    text-transform: uppercase;
    letter-spacing: 0.5px;
    color: #4a5568;
    font-weight: 600;
    margin-bottom: 2px;
}

.ui-mock-item {
    display: flex;
    align-items: center;
    gap: 4px;
    font-size: 8px;
    color: #94a3b8;
    padding: 2px 4px;
    border-radius: 3px;
}

.ui-mock-dot {
    width: 4px;
    height: 4px;
    border-radius: 50%;
    background: #10b981;
}

/* Example query card */
.query-card {
    display: flex;
    flex-direction: column;
    gap: 6px;
    padding: 12px 14px;
    background: rgba(255,255,255,0.03);
    border: 1px solid rgba(255,255,255,0.07);
    border-radius: 10px;
    margin: 8px 0;
}

.query-intent-badge {
    display: inline-flex;
    align-items: center;
    padding: 1px 6px;
    border-radius: 10px;
    font-size: 9px;
    font-weight: 600;
    white-space: nowrap;
}

.guide-footer {
    text-align: center;
    padding: 20px;
    border-top: 1px solid rgba(255,255,255,0.06);
    margin-top: 32px;
    font-size: 12px;
    color: #4a5568;
}
</style>
""", unsafe_allow_html=True)


# ── Header ──────────────────────────────────────────────
st.markdown("""
<div class="guide-header">
    <div style="display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;">
        <div>
            <h1>🧭 NexusOps — New User Guide</h1>
            <p>Learn how to use the AI-powered Product Operations Assistant</p>
        </div>
        <a href="/" target="_self" style="display:inline-flex;align-items:center;gap:6px;padding:8px 16px;border-radius:8px;background:rgba(255,255,255,0.04);border:1px solid rgba(255,255,255,0.1);color:#94a3b8;font-size:13px;font-weight:500;text-decoration:none;">🗼 Back to Chat</a>
    </div>
</div>
""", unsafe_allow_html=True)


# ── Tab Navigation ──────────────────────────────────────
tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
    "🗺️ Overview",
    "🧭 Layout",
    "⚡ Quick Start",
    "🔗 Integrations",
    "💬 Ask AI",
    "🎯 Pro Tips",
])

# ── Tab 1: Overview ────────────────────────────────────
with tab1:
    st.markdown("""
    <div class="guide-section-title">🗺️ Welcome to NexusOps</div>
    <div class="guide-section-sub">An AI PM assistant built for 2026's real tool stack</div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="guide-callout info">
        <span style="font-size:24px;">🗼</span>
        <div>
            <strong>What is NexusOps?</strong><br>
            It's a single AI assistant that reads your Jira sprints, Notion PRDs, Figma designs, Miro flows, and product analytics — then answers any PM question in natural language. No more tab-switching or manual report writing.
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="guide-action-item">
        <div class="guide-action-idx">1</div>
        <div><strong style="color:#e2e8f0;">Sprint Health Briefing</strong> — Get a real-time summary of any sprint: what's done, what's blocked, what's at risk, and links to related docs.</div>
    </div>
    <div class="guide-action-item">
        <div class="guide-action-idx">2</div>
        <div><strong style="color:#e2e8f0;">Feature Deep Dive</strong> — Ask about any feature and get a full brief: PRD goals, Jira ticket status, usage metrics, and open UX questions in one card.</div>
    </div>
    <div class="guide-action-item">
        <div class="guide-action-idx">3</div>
        <div><strong style="color:#e2e8f0;">Stakeholder Update Generator</strong> — Type one request and receive a professional, email-ready weekly update with highlights, risks, metrics, and next steps.</div>
    </div>
    <div class="guide-action-item">
        <div class="guide-action-idx">4</div>
        <div><strong style="color:#e2e8f0;">Feedback Synthesis</strong> — Ask the AI to synthesize risks and open questions across all active features into a prioritised action list.</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="guide-callout tip">
        <span style="font-size:24px;">✅</span>
        <div>
            <strong>Works with or without an AI API key.</strong> In demo mode, all responses are pre-built from the sample data and look completely realistic for portfolio or demo purposes.
        </div>
    </div>
    """, unsafe_allow_html=True)


# ── Tab 2: Layout ──────────────────────────────────────
with tab2:
    st.markdown("""
    <div class="guide-section-title">🧭 The Application Layout</div>
    <div class="guide-section-sub">Every part of the screen has a specific role</div>
    """, unsafe_allow_html=True)

    # Live UI Mock
    st.markdown("""
    <div style="background:rgba(0,0,0,0.4);border-radius:12px;overflow:hidden;border:1px solid rgba(255,255,255,0.08);">
        <div style="display:flex;align-items:center;gap:6px;padding:8px 12px;background:rgba(255,255,255,0.03);border-bottom:1px solid rgba(255,255,255,0.05);">
            <div style="width:10px;height:10px;border-radius:50%;background:#ef4444;"></div>
            <div style="width:10px;height:10px;border-radius:50%;background:#f59e0b;"></div>
            <div style="width:10px;height:10px;border-radius:50%;background:#10b981;"></div>
            <span style="font-size:10px;color:#4a5568;margin-left:8px;">localhost:8501 — NexusOps</span>
        </div>
        <div class="ui-mock">
            <div class="ui-mock-sidebar">
                <div style="display:flex;align-items:center;gap:4px;margin-bottom:4px;">
                    <div style="width:16px;height:16px;background:linear-gradient(135deg,#6366f1,#8b5cf6);border-radius:3px;font-size:8px;display:flex;align-items:center;justify-content:center;">🗼</div>
                    <span style="font-size:8px;font-weight:700;">NexusOps</span>
                </div>
                <div class="ui-mock-label">Project</div>
                <div class="ui-mock-item" style="background:rgba(99,102,241,0.1);">🚀 Project Nexus</div>
                <div class="ui-mock-label" style="margin-top:4px;">Sources</div>
                <div class="ui-mock-item"><div class="ui-mock-dot"></div>Jira · 30 issues</div>
                <div class="ui-mock-item"><div class="ui-mock-dot"></div>Notion · 4 docs</div>
                <div class="ui-mock-item"><div class="ui-mock-dot"></div>Figma · 2 features</div>
                <div class="ui-mock-item"><div class="ui-mock-dot"></div>Miro · 2 boards</div>
                <div class="ui-mock-item"><div class="ui-mock-dot"></div>Analytics</div>
            </div>
            <div class="ui-mock-main">
                <div style="font-size:10px;font-weight:700;color:#e2e8f0;">AI PM Assistant</div>
                <div style="display:grid;grid-template-columns:1fr 1fr;gap:4px;">
                    <div style="padding:4px 6px;border-radius:4px;border:1px solid rgba(99,102,241,0.3);background:rgba(99,102,241,0.08);font-size:7px;color:#818cf8;">🏃 Sprint Summary</div>
                    <div style="padding:4px 6px;border-radius:4px;border:1px solid rgba(255,255,255,0.07);font-size:7px;color:#94a3b8;">🔍 Feature Deep Dive</div>
                    <div style="padding:4px 6px;border-radius:4px;border:1px solid rgba(255,255,255,0.07);font-size:7px;color:#94a3b8;">📨 Stakeholder Update</div>
                    <div style="padding:4px 6px;border-radius:4px;border:1px solid rgba(255,255,255,0.07);font-size:7px;color:#94a3b8;">💡 Feedback Synthesis</div>
                </div>
                <div style="padding:4px 6px;border-radius:4px;background:rgba(99,102,241,0.08);border:1px solid rgba(99,102,241,0.2);font-size:7px;color:#94a3b8;margin-top:auto;">Ask about sprint health…</div>
            </div>
            <div class="ui-mock-right">
                <div class="ui-mock-label">Sprint 24</div>
                <div style="width:50px;height:50px;border-radius:50%;border:6px solid #6366f1;margin:8px auto;position:relative;border-right-color:#10b981;border-bottom-color:#f43f5e;">
                    <span style="position:absolute;top:50%;left:50%;transform:translate(-50%,-50%);font-size:9px;font-weight:700;">40%</span>
                </div>
                <div style="font-size:8px;color:#4a5568;margin-top:6px;">Latest DAU</div>
                <div style="font-size:12px;font-weight:700;">540</div>
                <div style="font-size:8px;color:#4a5568;margin-top:4px;">Onboarding</div>
                <div style="font-size:12px;font-weight:700;">68%</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("")

    st.markdown("""
    <div class="guide-action-item">
        <span style="font-size:18px;">←</span>
        <div><strong style="color:#e2e8f0;">Left Sidebar:</strong> Project & sprint selector, connected source badges (Jira, Notion, Figma, Miro, Analytics), AI kill switch, demo mode, file upload, and developer credit.</div>
    </div>
    <div class="guide-action-item">
        <span style="font-size:18px;">↕</span>
        <div><strong style="color:#e2e8f0;">Centre Chat Panel:</strong> Your main workspace. All questions go here. Shortcut cards on the welcome screen and the chat input help you get started instantly.</div>
    </div>
    <div class="guide-action-item">
        <span style="font-size:18px;">→</span>
        <div><strong style="color:#e2e8f0;">Dashboard Page:</strong> Sprint velocity charts, feature health metrics, Notion doc freshness, and integration status — accessible from the sidebar navigation.</div>
    </div>
    """, unsafe_allow_html=True)


# ── Tab 3: Quick Start ─────────────────────────────────
with tab3:
    st.markdown("""
    <div class="guide-section-title">⚡ Your First Query in 30 Seconds</div>
    <div class="guide-section-sub">Three ways to start — choose what works for you</div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="guide-callout info">
        <span style="font-size:24px;">💡</span>
        <div>
            <strong>Method 1 — Shortcut Cards (Fastest):</strong> On the main page, click any of the four large shortcut buttons. Each one fires a detailed, pre-written prompt tailored for that workflow.
        </div>
    </div>

    <div class="guide-callout info">
        <span style="font-size:24px;">🏷️</span>
        <div>
            <strong>Method 2 — Chat Input:</strong> The chat input at the bottom of the page is always available. Type any question and press Enter.
        </div>
    </div>

    <div class="guide-callout info">
        <span style="font-size:24px;">✍️</span>
        <div>
            <strong>Method 3 — Demo Mode:</strong> Click "Run Demo" in the sidebar to watch a 3-step automated demo: sprint review → blocker analysis → stakeholder update.
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="guide-action-item">
        <div class="guide-action-idx">✓</div>
        <div>Try: <em style="color:#06b6d4;">"Give me a health summary of Sprint 24"</em> → AI responds with stats, blockers, and related docs.</div>
    </div>
    <div class="guide-action-item">
        <div class="guide-action-idx">✓</div>
        <div>Try: <em style="color:#06b6d4;">"Deep dive on the AI Insights Dashboard"</em> → PRD summary + Jira status + analytics + Figma open questions.</div>
    </div>
    <div class="guide-action-item">
        <div class="guide-action-idx">✓</div>
        <div>Try: <em style="color:#06b6d4;">"Draft a weekly stakeholder update for Project Nexus"</em> → Ready-to-send email with all sections filled.</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="guide-callout tip">
        <span style="font-size:24px;">⏱️</span>
        <div>
            <strong>Spinner = AI is working.</strong> You'll see a spinner while the response is being generated. Responses typically take 3–8 seconds with a live API key, or are instant in demo mode.
        </div>
    </div>
    """, unsafe_allow_html=True)


# ── Tab 4: Integrations ───────────────────────────────
with tab4:
    st.markdown("""
    <div class="guide-section-title">🔗 Connected Data Sources</div>
    <div class="guide-section-sub">All 5 sources are indexed and always available to the AI</div>
    """, unsafe_allow_html=True)

    integrations = [
        ("🟦", "Jira", "#0052CC", "Sprint issues, statuses, story points, blockers, ownership, priority", "2 sprints loaded: Sprint 24 (active) and Sprint 25 (upcoming). Change the sprint in the sidebar dropdown."),
        ("📝", "Notion", "#ffffff", "PRDs, feature specs, meeting notes, success metrics, open questions", "3 PRDs indexed: AI Insights Dashboard, Onboarding Revamp, Mobile Push Notifications."),
        ("🎨", "Figma", "#A259FF", "Design screen descriptions, open UX questions, review status", "4 screens across 2 features. The AI references Figma notes when doing feature deep dives."),
        ("🟣", "Miro", "#FFD02F", "User journey maps, flow diagrams, retrospective sticky notes", "2 boards: Project Nexus Journey Map + Sprint 24 Retrospective."),
        ("📊", "Analytics", "#00B58A", "DAU, WAU, conversion rates, error rates, funnel steps, session length", "30 days of Amplitude-style data for AI Insights, Onboarding, and Push features."),
    ]

    for icon, name, color, what, how in integrations:
        st.markdown(f"""
        <div class="guide-intg-card">
            <div style="font-size:24px;width:36px;flex-shrink:0;display:flex;align-items:center;justify-content:center;">{icon}</div>
            <div style="flex:1;">
                <div style="display:flex;align-items:center;gap:8px;margin-bottom:4px;">
                    <span style="font-size:13px;font-weight:700;">{name}</span>
                    <span style="font-size:9px;padding:2px 6px;border-radius:10px;background:rgba(16,185,129,0.1);border:1px solid rgba(16,185,129,0.2);color:#10b981;font-weight:600;">CONNECTED</span>
                </div>
                <div style="font-size:12px;color:#4a5568;margin-bottom:4px;">What it provides: <span style="color:#94a3b8;">{what}</span></div>
                <div style="font-size:12px;color:#4a5568;">Current data: <span style="color:#94a3b8;">{how}</span></div>
            </div>
        </div>
        """, unsafe_allow_html=True)


# ── Tab 5: Ask AI ──────────────────────────────────────
with tab5:
    st.markdown("""
    <div class="guide-section-title">💬 Asking the AI Anything</div>
    <div class="guide-section-sub">Real example queries and what outputs to expect</div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="guide-callout info">
        <span style="font-size:24px;">🤖</span>
        <div>
            The AI <strong>automatically detects your intent</strong> — sprint health, feature deep dive, stakeholder update, or general. You don't need to use specific commands; just ask naturally.
        </div>
    </div>
    """, unsafe_allow_html=True)

    examples = [
        ("Give me a health summary of Sprint 24", "Sprint Health", "#6366f1", "Stats table, blocker list with NEX IDs, related Notion/Figma links, next steps"),
        ("Deep dive on the AI Insights Dashboard feature", "Feature Deep Dive", "#06b6d4", "PRD goal & scope, Jira epic status, 30-day analytics trend, Figma open UX questions"),
        ("Draft a weekly stakeholder update for Project Nexus", "Stakeholder Update", "#10b981", "Highlights, Lowlights, Metrics Snapshot table, Next Steps & Asks — email-ready"),
        ("What are the biggest risks across all active features?", "Feedback Synthesis", "#f59e0b", "Cross-feature risk synthesis, open questions, suggested priority actions"),
        ("Which sprint issues are blocked and why?", "Sprint Health", "#6366f1", "Filtered blocker list with dependency chains and owner details"),
        ("What are the success metrics for Onboarding Revamp?", "Feature Deep Dive", "#06b6d4", "PRD success metrics section, current analytics vs targets, trend direction"),
    ]

    for query, intent, color, output in examples:
        st.markdown(f"""
        <div class="query-card">
            <div style="display:flex;align-items:center;gap:8px;">
                <span style="font-size:11px;font-style:italic;color:#06b6d4;">"{query}"</span>
                <span class="query-intent-badge" style="background:{color}18;border:1px solid {color}40;color:{color};">{intent}</span>
            </div>
            <div style="font-size:11px;color:#4a5568;padding-left:4px;">↳ Output: {output}</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("""
    <div class="guide-callout tip">
        <span style="font-size:24px;">🏷️</span>
        <div>
            Each AI response shows an <strong>intent badge</strong> (e.g. "🏃 Sprint", "🔍 Feature") so you always know which workflow was triggered.
        </div>
    </div>
    """, unsafe_allow_html=True)


# ── Tab 6: Pro Tips ────────────────────────────────────
with tab6:
    st.markdown("""
    <div class="guide-section-title">🎯 Pro Tips for Power Users</div>
    <div class="guide-section-sub">Get the most out of NexusOps in your workflow</div>
    """, unsafe_allow_html=True)

    tips = [
        ("🎯", "Be specific about sprint numbers", "Say \"Sprint 24\" or \"Sprint 25\" in your query to ensure the right sprint data is loaded. The system defaults to Sprint 24 if unspecified."),
        ("🔄", "Switch sprints from the sidebar", "Use the \"Active Sprint\" dropdown in the left sidebar to change the sprint. The dashboard updates to reflect the new sprint automatically."),
        ("📊", "Check the dashboard for visual data", "Navigate to the Dashboard page for sprint velocity charts, feature health metrics, Notion doc freshness, and integration health."),
        ("⚡", "Use shortcut buttons to get started fast", "The four shortcut buttons on the main page fire pre-written prompts tailored for Sprint Summary, Feature Deep Dive, Stakeholder Update, and Feedback Synthesis."),
        ("📝", "Feature names are case-flexible", "You can say \"ai insights\", \"AI Insights Dashboard\", or \"insights dashboard\" — the system will match the right feature."),
        ("🔑", "Add AI API key for live responses", "Set AI_API_KEY in Streamlit Cloud Secrets or environment variables to switch from demo mode to live AI-powered responses."),
    ]

    for icon, tip, detail in tips:
        st.markdown(f"""
        <div class="guide-action-item">
            <div style="font-size:20px;flex-shrink:0;">{icon}</div>
            <div>
                <div style="font-weight:600;color:#e2e8f0;margin-bottom:3px;">{tip}</div>
                <div style="font-size:12px;color:#4a5568;line-height:1.5;">{detail}</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("""
    <div class="guide-callout tip">
        <span style="font-size:24px;">🚀</span>
        <div>
            <strong>Use it like a morning routine:</strong> Open NexusOps → click "Sprint Summary" → review blockers → click "Stakeholder Update" → copy and send. Total time: under 3 minutes.
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div style="text-align:center;padding:12px 0;font-size:13px;color:#4a5568;">
        Built with ❤️ by <strong style="color:#818cf8;">Prakush Shende</strong> · AI NexusOps v1.0
    </div>
    """, unsafe_allow_html=True)


# ── Footer ──────────────────────────────────────────────
st.markdown("""
<div class="guide-footer">
    Developed by <strong style="color:#94a3b8;">Prakush Shende</strong> · AI NexusOps v1.0 · 2026
</div>
""", unsafe_allow_html=True)
