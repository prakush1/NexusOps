"""
tools.py — Data aggregation functions for each intent.
"""
from data_loader import (
    load_sprint_data,
    load_all_sprints,
    load_notion_docs,
    load_figma_notes,
    load_miro_boards,
    load_analytics_metrics,
    get_sprint_stats,
)
from rag_engine import get_all_chunks_for_feature
from typing import Optional


def get_sprint_issues(sprint_id: str) -> Optional[dict]:
    """Get sprint issues and stats by sprint ID."""
    data = load_sprint_data(sprint_id)
    if not data:
        all_sprints = load_all_sprints()
        match = None
        for s in all_sprints:
            if sprint_id.replace("sprint_", "sprint ").lower() in s["sprint"]["name"].lower():
                match = s
                break
        if not match:
            return None
        data = match
    return {
        "sprint": data["sprint"],
        "issues": data["issues"],
        "stats": get_sprint_stats(data),
    }


def get_feature_docs(feature_name: str) -> dict:
    """Get all docs related to a feature across Notion, Figma, Miro, and RAG."""
    fl = feature_name.lower()

    notion = [
        doc for doc in load_notion_docs()
        if fl in (doc.get("feature") or "").lower()
        or fl in doc["title"].lower()
        or fl in doc["content"].lower()
    ]

    figma = [
        note for note in load_figma_notes()
        if fl in note["feature"].lower()
    ]

    miro_results = []
    for board in load_miro_boards():
        for flow in board.get("flows", []):
            if fl in flow["description"].lower() or fl in flow["flow"].lower():
                miro_results.append({"board": board["board"], **flow})

    rag_chunks = get_all_chunks_for_feature(feature_name)
    return {"notion": notion, "figma": figma, "miro": miro_results, "rag_chunks": rag_chunks}


def get_metrics_for_feature(feature_name: str) -> Optional[dict]:
    """Get analytics metrics and trends for a feature."""
    rows = load_analytics_metrics(feature_name)
    if not rows:
        return None

    last_row = rows[-1]
    n = len(rows)
    avg_dau = round(sum(r.get("dau", 0) for r in rows) / n)
    avg_conversion = round(sum(r.get("conversion_rate", 0) for r in rows) / n, 2)
    avg_error_rate = round(sum(r.get("error_rate", 0) for r in rows) / n, 3)
    avg_session = round(sum(r.get("avg_session_minutes", 0) for r in rows) / n, 1)

    first7 = rows[:7]
    last7 = rows[-7:]
    first7_avg = sum(r.get("dau", 0) for r in first7) / max(len(first7), 1)
    last7_avg = sum(r.get("dau", 0) for r in last7) / max(len(last7), 1)
    dau_trend = round((last7_avg - first7_avg) / max(first7_avg, 1) * 100, 1)

    return {
        "feature": feature_name,
        "data_points": n,
        "latest": last_row,
        "summary": {
            "avg_dau": avg_dau,
            "avg_conversion": avg_conversion,
            "avg_error_rate": avg_error_rate,
            "avg_session": avg_session,
            "dau_trend": dau_trend,
        },
        "series": [
            {"date": r["date"], "dau": r.get("dau", 0), "conversion_rate": r.get("conversion_rate", 0), "error_rate": r.get("error_rate", 0)}
            for r in rows
        ],
    }


def get_all_project_data(project_name: str) -> dict:
    """Get all data for a project: sprints, issues, docs, metrics."""
    pl = project_name.lower()
    sprints = [s for s in load_all_sprints() if pl in s["sprint"]["project"].lower()]
    all_issues = [issue for s in sprints for issue in s["issues"]]

    return {
        "sprints": sprints,
        "all_issues": all_issues,
        "blocked": [i for i in all_issues if i["status"] == "Blocked"],
        "in_progress": [i for i in all_issues if i["status"] == "In Progress"],
        "done": [i for i in all_issues if i["status"] == "Done"],
        "todo": [i for i in all_issues if i["status"] == "To Do"],
        "critical": [i for i in all_issues if i.get("priority") == "Critical" and i["status"] != "Done"],
        "notion": load_notion_docs(),
        "metrics": {
            "AI Insights Dashboard": get_metrics_for_feature("AI Insights Dashboard"),
            "Onboarding": get_metrics_for_feature("Onboarding"),
            "Push Notifications": get_metrics_for_feature("Push Notifications"),
        },
    }
