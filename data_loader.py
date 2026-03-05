"""
data_loader.py — Loads all project data (Jira, Notion, Figma, Miro, Analytics).
"""
import json
import os
import csv
import re
from typing import Optional

DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")


# ── Jira ────────────────────────────────────────────────
def load_sprint_data(sprint_id: str) -> Optional[dict]:
    """Load a single sprint JSON by ID (e.g. 'sprint_24')."""
    try:
        file_path = os.path.join(DATA_DIR, "jira", f"{sprint_id}.json")
        if not os.path.exists(file_path):
            return None
        with open(file_path, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return None


def load_all_sprints() -> list[dict]:
    """Load all sprint JSON files from data/jira/."""
    jira_dir = os.path.join(DATA_DIR, "jira")
    sprints = []
    for fname in sorted(os.listdir(jira_dir)):
        if fname.endswith(".json"):
            with open(os.path.join(jira_dir, fname), "r", encoding="utf-8") as f:
                sprints.append(json.load(f))
    return sprints


# ── Notion ──────────────────────────────────────────────
def load_notion_docs() -> list[dict]:
    """Load all Notion markdown docs from data/notion/."""
    notion_dir = os.path.join(DATA_DIR, "notion")
    docs = []
    for fname in sorted(os.listdir(notion_dir)):
        if fname.endswith(".md"):
            with open(os.path.join(notion_dir, fname), "r", encoding="utf-8") as f:
                content = f.read()
            title_match = re.search(r"^# (.+)", content, re.MULTILINE)
            feature = fname.replace("prd_", "").replace("_", " ").replace(".md", "")
            docs.append({
                "id": fname.replace(".md", ""),
                "title": title_match.group(1) if title_match else feature,
                "content": content,
                "feature": feature,
                "type": "prd" if fname.startswith("prd_") else "meeting_notes",
            })
    return docs


# ── Figma ───────────────────────────────────────────────
def load_figma_notes() -> list[dict]:
    """Load Figma design notes from data/figma/design_notes.json."""
    file_path = os.path.join(DATA_DIR, "figma", "design_notes.json")
    with open(file_path, "r", encoding="utf-8") as f:
        return json.load(f)


# ── Miro ────────────────────────────────────────────────
def load_miro_boards() -> list[dict]:
    """Load Miro flow descriptions from data/miro/flow_descriptions.json."""
    file_path = os.path.join(DATA_DIR, "miro", "flow_descriptions.json")
    with open(file_path, "r", encoding="utf-8") as f:
        return json.load(f)


# ── Analytics ───────────────────────────────────────────
def load_analytics_metrics(feature: Optional[str] = None) -> list[dict]:
    """Load analytics metrics CSV; optionally filter by feature name."""
    file_path = os.path.join(DATA_DIR, "analytics", "metrics.csv")
    rows = []
    with open(file_path, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            parsed = {}
            for key, val in row.items():
                key = key.strip()
                val = val.strip() if val else "0"
                if key in ("date", "feature"):
                    parsed[key] = val
                else:
                    try:
                        parsed[key] = float(val)
                    except ValueError:
                        parsed[key] = val
            rows.append(parsed)
    if feature:
        normalised = feature.lower()
        rows = [r for r in rows if normalised in r.get("feature", "").lower()]
    return rows


# ── Sprint Stats ────────────────────────────────────────
def get_sprint_stats(sprint: dict) -> dict:
    """Compute summary statistics for a sprint."""
    issues = sprint.get("issues", [])
    total = len(issues)
    done = sum(1 for i in issues if i["status"] == "Done")
    in_progress = sum(1 for i in issues if i["status"] == "In Progress")
    blocked = sum(1 for i in issues if i["status"] == "Blocked")
    to_do = sum(1 for i in issues if i["status"] == "To Do")
    total_sp = sum(i.get("story_points", 0) for i in issues)
    done_sp = sum(i.get("story_points", 0) for i in issues if i["status"] == "Done")
    blocked_issues = [i for i in issues if i["status"] == "Blocked"]
    critical_issues = [i for i in issues if i.get("priority") == "Critical" and i["status"] != "Done"]
    return {
        "total": total,
        "done": done,
        "in_progress": in_progress,
        "blocked": blocked,
        "to_do": to_do,
        "total_sp": total_sp,
        "done_sp": done_sp,
        "blocked_issues": blocked_issues,
        "critical_issues": critical_issues,
    }
