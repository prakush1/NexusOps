# PRD: AI Insights Dashboard
**Feature ID:** NEX-AI-001  
**Status:** In Development  
**Owner:** Priya Sharma  
**Last Updated:** 2026-02-28  
**Epic:** AI Insights Dashboard

---

## Goal
Enable product teams and executives to query their product analytics in natural language and receive chart-backed, AI-generated insights — reducing the time from question to insight from hours to seconds.

## Background & Problem
Currently, PMs and leads must manually query Amplitude, build Power BI dashboards, and write up findings in Notion or email. This process takes 2–4 hours per weekly insight cycle and produces inconsistent reports. The AI Insights Dashboard removes this friction by providing a conversational interface backed by real-time metric aggregation.

## Scope (In)
- Natural language query interface for product metrics
- Supported metrics: DAU, WAU, MAU, feature usage, funnel conversion, error rates, session length
- AI-generated text interpretation alongside chart visualisation
- Export to PDF / shareable link
- Feedback mechanism (thumbs up/down per response)

## Non-Goals
- Predictive forecasting or anomaly detection (Phase 2)
- Admin-level raw data export
- Integration with external BI tools beyond Amplitude

## Target Users
- Product Managers (primary)
- Engineering Leads (secondary)
- C-suite stakeholders (read-only dashboard view)

## User Stories
1. As a PM, I want to ask "What is the DAU trend for the Onboarding flow this month?" and receive a line chart with a one-paragraph AI interpretation.
2. As a PM, I want to compare two features' conversion rates side by side via natural language.
3. As a lead, I want to export the AI insight report to PDF for my weekly stakeholder update.

## Success Metrics
- **Time-to-insight**: < 10 seconds from query submission to full response
- **NLQ accuracy**: > 85% relevant response rate (measured by thumbs-up rate)
- **Weekly active users**: > 60% of PM team actively using within 4 weeks of launch
- **Report export rate**: > 30% of sessions include at least one PDF export

## Open Questions
1. Should we support follow-up questions in the same session (multi-turn)? [Decision needed by Sprint 25 planning]
2. What is the data freshness SLA acceptable to stakeholders — real-time vs 1-hour lag? [Pending infrastructure discussion]
3. How do we handle sensitive revenue metrics — role-based access or separate dashboard? [Security review pending]

## Key Dependencies
- NEX-101: Data pipeline integration (blocking)
- Analytics team: Amplitude schema documentation (in progress)
- Security: RBAC design for sensitive metrics (not started)

## Risks
- **High**: NLQ accuracy may be below threshold for complex multi-metric queries; mitigation: constrained query templates
- **Medium**: Data pipeline latency may cause perceived slowness; mitigation: streaming response UI
- **Low**: PDF export may have layout issues across browsers; mitigation: headless Chrome server-side rendering
