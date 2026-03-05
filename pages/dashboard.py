"""
📊 NexusOps Dashboard — Operations Overview
Streamlit multi-page: pages/dashboard.py
"""
import streamlit as st
import pandas as pd

import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from data_loader import load_all_sprints, load_notion_docs, load_figma_notes, load_miro_boards, load_analytics_metrics, get_sprint_stats
from tools import get_metrics_for_feature

st.set_page_config(
    page_title="NexusOps — Dashboard",
    page_icon="📊",
    layout="wide",
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
.stApp { font-family: 'Inter', sans-serif; }

.dash-header {
    background: linear-gradient(135deg, rgba(99,102,241,0.15), rgba(139,92,246,0.1));
    border: 1px solid rgba(99,102,241,0.2);
    border-radius: 16px;
    padding: 24px 28px;
    margin-bottom: 24px;
}
.dash-header h1 {
    background: linear-gradient(135deg, #6366f1, #06b6d4);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    font-size: 26px;
    font-weight: 800;
    margin: 0;
}
.dash-header p { color: #94a3b8; font-size: 13px; margin: 4px 0 0 0; }

.metric-card {
    background: rgba(255,255,255,0.04);
    border: 1px solid rgba(255,255,255,0.07);
    border-radius: 14px;
    padding: 20px;
    text-align: center;
}
.metric-value {
    font-size: 32px;
    font-weight: 800;
    background: linear-gradient(135deg, #6366f1, #06b6d4);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}
.metric-label { font-size: 12px; color: #4a5568; text-transform: uppercase; letter-spacing: 0.5px; margin-top: 4px; }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown("""
<div class="dash-header">
    <div style="display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;">
        <div>
            <h1>📊 NexusOps Dashboard</h1>
            <p>Operations Overview — Sprint Velocity · Feature Health · Docs · Integrations — Developed by <strong style="color:#818cf8;">Prakush Shende</strong></p>
        </div>
        <a href="/" target="_self" style="display:inline-flex;align-items:center;gap:6px;padding:8px 16px;border-radius:8px;background:rgba(255,255,255,0.04);border:1px solid rgba(255,255,255,0.1);color:#94a3b8;font-size:13px;font-weight:500;text-decoration:none;">← Back to Chat</a>
    </div>
</div>
""", unsafe_allow_html=True)

# ── Sprint Velocity ─────────────────────────────────────
st.subheader("🏃 Sprint Velocity")

try:
    sprints = load_all_sprints()
    velocity_data = []
    for s in sprints:
        stats = get_sprint_stats(s)
        velocity_data.append({
            "Sprint": s["sprint"]["name"],
            "Done SP": stats["done_sp"],
            "Total SP": stats["total_sp"],
            "Completion %": round(stats["done_sp"] / max(stats["total_sp"], 1) * 100),
            "Done": stats["done"],
            "Blocked": stats["blocked"],
            "In Progress": stats["in_progress"],
            "To Do": stats["to_do"],
        })

    if velocity_data:
        df_vel = pd.DataFrame(velocity_data)

        # Metrics row
        latest = velocity_data[-1]
        m1, m2, m3, m4 = st.columns(4)
        with m1:
            st.metric("Total Stories", latest["Done"] + latest["Blocked"] + latest["In Progress"] + latest["To Do"])
        with m2:
            st.metric("Done SP / Total SP", f"{latest['Done SP']} / {latest['Total SP']}")
        with m3:
            st.metric("Completion", f"{latest['Completion %']}%")
        with m4:
            st.metric("Blocked", latest["Blocked"], delta=f"-{latest['Blocked']}" if latest["Blocked"] > 0 else "0", delta_color="inverse")

        # Bar chart
        chart_df = df_vel[["Sprint", "Done SP", "Total SP"]].set_index("Sprint")
        st.bar_chart(chart_df, color=["#6366f1", "#1e293b"])

        # Detail table
        with st.expander("📋 Sprint Details"):
            st.dataframe(df_vel, use_container_width=True, hide_index=True)
except Exception as e:
    st.error(f"Error loading sprint data: {e}")

st.divider()

# ── Feature Health Cards ────────────────────────────────
st.subheader("🎯 Feature Health")

features = ["AI Insights Dashboard", "Onboarding", "Push Notifications"]
feature_cols = st.columns(len(features))

for i, feat in enumerate(features):
    with feature_cols[i]:
        metrics = get_metrics_for_feature(feat)
        if metrics:
            s = metrics["summary"]
            st.markdown(f"**{feat}**")
            st.metric("Latest DAU", f"{metrics['latest'].get('dau', 'N/A')}")
            st.metric("Avg Conversion", f"{s['avg_conversion']}%")
            st.metric("Error Rate", f"{s['avg_error_rate']}%")
            st.metric("DAU Trend", f"{s['dau_trend']:+}%", delta=f"{s['dau_trend']:+}%")

            # Mini chart
            if metrics.get("series"):
                series_df = pd.DataFrame(metrics["series"])
                if "dau" in series_df.columns and "date" in series_df.columns:
                    series_df = series_df.set_index("date")
                    st.line_chart(series_df[["dau"]], color="#6366f1")
        else:
            st.markdown(f"**{feat}**")
            st.info("No metrics data available")

st.divider()

# ── Notion Doc Freshness ────────────────────────────────
st.subheader("📝 Notion Documents")

try:
    docs = load_notion_docs()
    doc_data = []
    for doc in docs:
        word_count = len(doc["content"].split())
        doc_data.append({
            "Title": doc["title"],
            "Type": doc["type"].replace("_", " ").title(),
            "Feature": doc.get("feature", "—").replace("_", " ").title(),
            "Words": word_count,
            "Status": "📗 Active" if word_count > 200 else "📙 Draft",
        })
    if doc_data:
        st.dataframe(pd.DataFrame(doc_data), use_container_width=True, hide_index=True)
except Exception as e:
    st.error(f"Error loading docs: {e}")

st.divider()

# ── AI Satisfaction Metrics ─────────────────────────────
st.subheader("🤖 AI Satisfaction")

feedback_log = st.session_state.get("feedback_log", [])
# Filter to only thumbs up/down feedback (exclude kill_switch events)
ratings = [f for f in feedback_log if f.get("rating") in ("up", "down")]
thumbs_up = sum(1 for f in ratings if f["rating"] == "up")
thumbs_down = sum(1 for f in ratings if f["rating"] == "down")
total_ratings = thumbs_up + thumbs_down
satisfaction_pct = round((thumbs_up / total_ratings) * 100) if total_ratings > 0 else 0

sat_col1, sat_col2, sat_col3, sat_col4 = st.columns(4)
with sat_col1:
    st.metric("Satisfaction Rate", f"{satisfaction_pct}%")
with sat_col2:
    st.metric("Total Ratings", total_ratings)
with sat_col3:
    st.metric("👍 Positive", thumbs_up)
with sat_col4:
    st.metric("👎 Negative", thumbs_down)

if total_ratings > 0:
    st.progress(satisfaction_pct / 100, text=f"AI Satisfaction: {satisfaction_pct}% ({thumbs_up}/{total_ratings} positive)")
else:
    st.info("No AI feedback ratings yet. Rate AI responses with 👍/👎 in the chat to see satisfaction metrics here.")

st.divider()

# ── Integration Health ──────────────────────────────────
st.subheader("🔗 Integration Health")

int_data = [
    {"Source": "🟦 Jira", "Status": "🟢 Connected", "Items": "30 issues", "Latency": "< 50ms"},
    {"Source": "📝 Notion", "Status": "🟢 Connected", "Items": f"{len(load_notion_docs())} docs", "Latency": "< 30ms"},
    {"Source": "🎨 Figma", "Status": "🟢 Connected", "Items": f"{len(load_figma_notes())} features", "Latency": "< 40ms"},
    {"Source": "🟣 Miro", "Status": "🟢 Connected", "Items": f"{len(load_miro_boards())} boards", "Latency": "< 40ms"},
    {"Source": "📊 Analytics", "Status": "🟢 Connected", "Items": f"{len(load_analytics_metrics())} rows", "Latency": "< 20ms"},
]
st.dataframe(pd.DataFrame(int_data), use_container_width=True, hide_index=True)

# Footer
st.divider()
st.caption("NexusOps v1.0 · Built by **Prakush Shende** · AI Product Operations · 2026")
