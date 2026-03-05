# PRD: Mobile Push Notifications
**Feature ID:** NEX-PUSH-003  
**Status:** In Development  
**Owner:** Carlos Vega  
**Last Updated:** 2026-02-28  
**Epic:** Mobile Push Notifications

---

## Goal
Drive re-engagement for dormant users (inactive > 7 days) and increase feature adoption by delivering contextually relevant push notifications to iOS and Android devices, targeting a 15% increase in WAU within 6 weeks of launch.

## Background & Problem
Our 30-day retention rate is 41%, well below the industry benchmark of 55% for SaaS tools. Exit surveys and Amplitude cohort analysis indicate that users forget about the product between sessions. Push notifications are the highest-leverage channel to address this, with median open rates of 20–30% in comparable products.

## Scope (In)
- Firebase Cloud Messaging (FCM) integration for iOS and Android
- Notification categories: product updates, feature alerts, weekly digest, custom reminders
- User preference centre (opt-in per category)
- Closed beta: 100 opted-in users
- Delivery and open rate analytics

## Non-Goals
- Email notifications (separate initiative)
- Rich media notifications with images (Phase 2)
- In-app notification centre (Phase 2)
- Web push notifications

## Target Users
- Mobile app users (iOS and Android)
- Focus: users with 1–7 day inactivity gap

## User Stories
1. As a user, I want to receive a weekly digest notification summarising what's new in the product.
2. As a user, I want to opt out of specific notification categories without disabling all notifications.
3. As a PM, I want to see delivery rate, open rate, and opt-out rate per notification campaign.

## Success Metrics
- **Delivery rate**: > 95% for opted-in users
- **Open rate**: > 20% for weekly digest notification
- **Opt-out rate**: < 5% within first 2 weeks
- **WAU uplift**: > 15% increase in WAU for notified cohort vs control group at 6 weeks

## Open Questions
1. Should weekly digest be AI-generated (personalised per user) or a static template? [PMDecision needed]
2. Do we need legal review for GDPR consent flow for EU users? [Legal team to confirm]

## Key Dependencies
- NEX-106: FCM backend scaffold (in progress)
- Mobile team: device token registration SDK update (in progress)
- Legal: GDPR consent mechanism review (not started)

## Risks
- **High**: GDPR opt-in requirement may delay EU release; mitigation: launch in non-EU regions first
- **Medium**: FCM delivery failures on some Android OEMs; mitigation: fallback to in-app banner
- **Low**: Open rate below target due to notification fatigue in category; mitigation: A/B test send times
