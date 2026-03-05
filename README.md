# 🗼 NexusOps — AI Product Operations Assistant

> A practical AI layer on top of the real PM tool stack, designed to reduce manual reporting and help PMs catch risks earlier.

Built by **Prakush Shende** · 2026

---

## 🎯 What Is This?

**NexusOps** is an AI Product Operations platform that connects Jira, Notion, Figma, Miro, and Analytics data to give PMs and leads a single AI assistant for:

- **Sprint Health** — instant summary with blockers, velocity, and risk signals
- **Feature Deep Dives** — PRD summary + Jira status + analytics trends + UX questions
- **Stakeholder Updates** — auto-generated email-ready briefings
- **Operations Dashboard** — velocity charts, feature health cards, integration status

---

## ✨ Key Features

| # | Feature | Description |
|---|---|---|
| 1 | 🧠 Multi-Turn Memory | AI remembers last 10 conversation turns for contextual follow-ups |
| 2 | 👍👎 Feedback | Rate every response with thumbs up/down |
| 3 | 📊 Full Dashboard | `/dashboard` page with velocity, feature health, Notion docs, integrations |
| 4 | 📎 File Upload | Upload `.md` or `.csv` files — auto-indexed into RAG corpus |
| 5 | 🔴 Blocker Alert | Auto-shows banner when Jira issues are blocked |
| 6 | ⬇️ Export Chat | Download full conversation as `.txt` file |
| 7 | 🔴🟢 AI Kill Switch | Toggle AI on/off — disabled state returns safety fallback |
| 8 | 🎲 Run Demo | Auto-play 3-step sprint review (no typing needed) |

---

## 🚀 Quick Start

### Prerequisites

- **Python** 3.9+ (check with `python --version`)
- **pip** (check with `pip --version`)

### Step 1: Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/nexusops.git
cd nexusops
```

### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 3: Run the App

```bash
streamlit run app.py
```

### Step 4: Open in Browser

Go to **[http://localhost:8501](http://localhost:8501)** — the app loads instantly!

> **No API key needed!** The app works 100% in demo mode with realistic pre-built responses.

---

## ☁️ Deploy on Streamlit Cloud

1. Push this repository to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Connect your GitHub repository
4. Set the main file path to `app.py`
5. (Optional) Add `AI_API_KEY` in Streamlit Cloud Secrets for live AI
6. Click **Deploy** — your app will be live in seconds!

### Adding API Key on Streamlit Cloud

In Streamlit Cloud → App Settings → Secrets, add:

```toml
AI_API_KEY = "your_gemini_api_key_here"
```

---

## 📁 Project Structure

```
nexusops/
├── app.py                    # Main Streamlit app (Chat UI)
├── pages/
│   └── dashboard.py          # Dashboard page (Velocity, Metrics, Docs)
├── data_loader.py            # Loads Jira, Notion, Figma, Miro, Analytics data
├── gemini_client.py          # AI engine + demo fallback logic
├── rag_engine.py             # RAG: retrieves context from all data sources
├── intent_router.py          # Intent classification from user messages
├── tools.py                  # Data aggregation functions
├── data/                     # Sample data (mirrors real tool exports)
│   ├── jira/                 # Sprint JSON files
│   ├── notion/               # PRDs and meeting notes (.md)
│   ├── figma/                # Design notes (JSON)
│   ├── miro/                 # Flow descriptions (JSON)
│   └── analytics/            # Metrics CSV
├── .streamlit/
│   └── config.toml           # Streamlit theme configuration
├── requirements.txt          # Python dependencies
├── .gitignore
└── README.md                 # ← You are here
```

---

## 🔗 Connected Data Sources

| Source | Data Type | How It's Used |
|---|---|---|
| **Jira** | Sprint issues (JSON) | Ticket status, story points, blockers, assignees |
| **Notion** | PRDs, meeting notes (.md) | Feature requirements, decisions, priorities |
| **Figma** | Design notes (JSON) | Screen descriptions, open UX questions, reviews |
| **Miro** | Flow descriptions (JSON) | User flows, sticky notes, board summaries |
| **Analytics** | Metrics (CSV) | DAU, WAU, conversion, error rates, session time |

All data is in the `data/` folder — **no external APIs required**.

---

## 🏗️ Tech Stack

| Layer | Technology |
|---|---|
| **Framework** | Streamlit |
| **Language** | Python 3.9+ |
| **AI Engine** | Google Generative AI SDK (with demo fallback) |
| **Data Processing** | Pandas |
| **Data Format** | JSON + Markdown + CSV |

---

## ⚙️ Configuration

### Environment Variables

```env
# Optional — leave empty for demo mode
AI_API_KEY=your_api_key_here
```

**Without API key:** Full demo mode with realistic pre-built responses.
**With API key:** Live AI-powered responses with context from all data sources.

---

## 📄 License

MIT License — free to use, modify, and distribute.

---

## 👨‍💻 Author

**Prakush Shende**
NexusOps · 2026

---

> *"This is a practical AI layer on top of the real PM tool stack used in 2026, designed to reduce manual reporting and help PMs catch risks earlier."*
