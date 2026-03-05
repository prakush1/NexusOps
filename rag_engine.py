"""
rag_engine.py — Keyword-based RAG document search across all data sources.
"""
import re
from data_loader import load_notion_docs, load_figma_notes, load_miro_boards, load_all_sprints

_corpus: list[dict] = []
_is_built = False


def _build_corpus():
    global _corpus, _is_built
    if _is_built:
        return
    _corpus = []

    # Notion docs
    try:
        for doc in load_notion_docs():
            _corpus.append({
                "id": doc["id"],
                "source": "notion",
                "feature": doc.get("feature", ""),
                "title": doc["title"],
                "content": doc["content"],
            })
    except Exception:
        pass

    # Figma notes
    try:
        for note in load_figma_notes():
            content = "\n\n".join(
                f"Screen: {s['screen']}\n{s['description']}\nOpen Questions: {'; '.join(s['open_questions'])}"
                for s in note.get("screens", [])
            )
            _corpus.append({
                "id": f"figma-{note['feature']}",
                "source": "figma",
                "feature": note["feature"],
                "title": f"Figma — {note['feature']}",
                "content": content,
            })
    except Exception:
        pass

    # Miro boards
    try:
        for board in load_miro_boards():
            content = "\n\n".join(
                f"Flow: {f['flow']}\n{f['description']}\nKey Notes: {'; '.join(f['sticky_notes'])}"
                for f in board.get("flows", [])
            )
            _corpus.append({
                "id": f"miro-{board['board']}",
                "source": "miro",
                "feature": board["board"],
                "title": board["board"],
                "content": content,
            })
    except Exception:
        pass

    # Jira issues
    try:
        for sprint in load_all_sprints():
            for issue in sprint.get("issues", []):
                _corpus.append({
                    "id": f"jira-{issue['id']}",
                    "source": "jira",
                    "feature": issue.get("epic", ""),
                    "title": f"[{issue['id']}] {issue['summary']}",
                    "content": f"{issue['summary']}\nStatus: {issue['status']}\nAssignee: {issue['assignee']}\nPriority: {issue['priority']}\n{issue.get('description', '')}",
                })
    except Exception:
        pass

    _is_built = True


def _tokenize(text: str) -> list[str]:
    return [t for t in re.sub(r"[^a-z0-9\s]", " ", text.lower()).split() if t]


def _score(query: str, chunk: dict) -> float:
    query_tokens = _tokenize(query)
    doc_tokens = set(_tokenize(chunk["title"] + " " + chunk["content"]))
    hits = 0
    for token in query_tokens:
        if token in doc_tokens:
            hits += 1
        feat = chunk.get("feature", "")
        if feat and token in feat.lower():
            hits += 2
    return hits / max(len(query_tokens), 1)


def search_documents(query: str, top_k: int = 5) -> list[dict]:
    """Search the corpus for relevant documents matching the query."""
    _build_corpus()
    scored = [(chunk, _score(query, chunk)) for chunk in _corpus]
    scored.sort(key=lambda x: x[1], reverse=True)
    return [s[0] for s in scored[:top_k] if s[1] > 0]


def get_all_chunks_for_feature(feature_name: str) -> list[dict]:
    """Get all document chunks mentioning a specific feature."""
    _build_corpus()
    fl = feature_name.lower()
    return [
        c for c in _corpus
        if (c.get("feature", "") and fl in c["feature"].lower())
        or fl in c["title"].lower()
        or fl in c["content"].lower()
    ]


def reset_corpus():
    """Reset the corpus so it gets rebuilt on next query."""
    global _corpus, _is_built
    _corpus = []
    _is_built = False
