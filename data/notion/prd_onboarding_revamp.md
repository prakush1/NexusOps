# PRD: Onboarding Revamp
**Feature ID:** NEX-ONB-002  
**Status:** Partially Shipped (Sprint 24)  
**Owner:** Tom Nguyen  
**Last Updated:** 2026-02-24  
**Epic:** Onboarding Revamp

---

## Goal
Reduce new-user drop-off during the onboarding flow from the current 38% to below 20% by redesigning the welcome, role-selection, and tutorial steps based on user research and session recording analysis.

## Background & Problem
Analytics showed that 38% of new users drop off before completing onboarding, with the steepest drop at Step 2 (role selection). Session recordings revealed confusion around the role taxonomy and a broken dropdown on iOS Safari. Secondary research identified that power users (engineers, senior PMs) abandon the tutorial as irrelevant.

## Scope (In)
- Redesigned welcome screen with clearer value proposition copy
- Simplified role selection (6 roles → 3 categories)
- Skip tutorial option for power users
- A/B test on welcome screen copy
- Mobile-first bug fixes (iOS Safari, Android Chrome)

## Non-Goals
- Personalised onboarding flows per role (Phase 3)
- Video walkthrough tutorials
- Integration with third-party onboarding tools (e.g. Userpilot)

## Target Users
- New users (first sign-up to first meaningful action)
- Focus segment: Individual Contributors (ICs) and Managers

## User Stories
1. As a new user, I want the role selection to be intuitive so I complete it on first try without confusion.
2. As a power user (re-signup), I want to skip the tutorial and go directly to the dashboard.
3. As a PM, I want to see A/B test results from the welcome screen copy experiment to decide which variant to ship.

## Success Metrics
- **Onboarding completion rate**: from 62% → ≥ 80% within 4 weeks of launch
- **Step 2 drop-off**: from 38% → < 15%
- **Tutorial skip rate**: tracked; target < 40% (high skip = too much friction for power users)
- **Time to first key action**: < 5 minutes from sign-up

## Open Questions
1. Should the welcome screen A/B test run for 2 or 4 weeks given current traffic volumes? [Decision pending]
2. Are we resetting existing users' onboarding state or only affecting new signups? [Engineering confirmed: new signups only]

## Key Dependencies
- LaunchDarkly: feature flag setup for A/B test (done)
- Design: updated Figma components delivered (done)
- Mobile QA: cross-platform regression suite run (in progress)

## Risks
- **Medium**: A/B test may not reach statistical significance in 2 weeks given current traffic; mitigation: extend to 4 weeks if needed
- **Low**: Role simplification may cause data quality issues in downstream analytics; mitigation: mapping layer in backend
