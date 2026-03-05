# PRD: NexusOps System — New User Onboarding
**Feature ID:** TOWER-OBD-001  
**Status:** Live (v1.0)  
**Owner:** Prakush Shende  
**Last Updated:** 2026-03-01  
**Type:** Internal System Guide / Product PRD

---

## Goal
Ensure every new user of the NexusOps can confidently run their first sprint summary, feature deep dive, or stakeholder update within 3 minutes of opening the application — without requiring any training session or documentation hunt.

## What is NexusOps?
NexusOps is an AI-powered product operations assistant that integrates data from Jira, Notion, Figma, Miro, and product analytics into a single conversational interface. It eliminates the need to manually cross-reference tools for sprint health checks, feature status updates, or stakeholder reporting.

**Built by:** Prakush Shende  
**Version:** 1.0 · 2026

---

## Problem This Guide Solves
First-time users of complex AI tools often feel overwhelmed by the range of possibilities. Without guidance, they may:
- Not discover the shortcut workflows (Sprint Summary, Deep Dive, etc.)
- Miss the Data Panel on the right (sprint donut, live blockers)  
- Not know which features are pre-loaded as data sources
- Fail to understand what types of questions the AI can reliably answer

## The 6-Step Onboarding Experience

### Step 1 — Overview
Explains the three core workflows (Sprint Health, Feature Deep Dive, Stakeholder Update) and the demo mode vs live AI mode distinction.

**Goal:** User understands what the tool does and what to expect before their first query.

### Step 2 — Layout
Interactive annotated UI mock showing all three panels:
- **Left Sidebar**: Project selector, sprint switcher, integration badges (5 connected sources)
- **Center Chat**: Welcome shortcuts, conversation area, thinking indicator, shortcut pills
- **Right Data Panel**: Sprint donut chart, velocity metric, analytics snapshot, live blockers

**Goal:** User can locate any feature on screen without confusion.

### Step 3 — Quick Start (30 seconds)
Three methods to start:
1. Click a shortcut card on the welcome screen (fastest)
2. Use pill shortcuts above the chat input (always visible)
3. Type a free-form natural language question

Example prompts demonstrated for each workflow.

**Goal:** User completes their first successful AI query.

### Step 4 — Integrations
Detailed breakdown of every connected source:
- Jira: Sprint 24 + Sprint 25 data, 15 issues
- Notion: 3 PRDs (AI Insights, Onboarding, Push Notifications)
- Figma: 4 screens, 6 open UX questions indexed
- Miro: 2 boards (Journey Map + Retro), 3 user flows
- Analytics: 30 days of Amplitude data

**Goal:** User knows exactly what data is available and how to query it.

### Step 5 — Asking the AI
6 real example queries with expected output descriptions. Intent detection explained (sprint_health, feature_deep_dive, stakeholder_update, feedback_synthesis). Intent badge system explained.

**Goal:** User knows how to phrase questions and what output format to expect.

### Step 6 — Pro Tips
6 power-user tips:
1. Be specific about sprint numbers
2. Use the sidebar sprint dropdown
3. Check the right panel after each query
4. Use pill shortcuts mid-conversation
5. Feature names are case-flexible
6. Add AI API key for live responses

**Goal:** User unlocks advanced productivity features.

---

## Access
- **Entry point**: "🧭 New User Guide" button in the sidebar footer (always visible)
- **Secondary entry**: 🧭 compass icon in the chat header
- **Behaviour**: Full-screen modal overlay, dismissible by clicking outside or pressing the close button. Can be re-opened at any time.

## Success Metrics
- **Time to first query**: < 60 seconds for users who read the guide
- **Guide completion rate**: > 70% (users who open the guide reach Step 6)
- **Workflow discovery**: All 4 shortcuts used at least once within first session

## Developer Credit
This system was designed and developed by **Prakush Shende** as a portfolio-grade AI PM product operations tool for 2026 AI PM roles.
