# How late each system reports

Measured 2026-12-23, read-only. No system was changed.
Delay = time the row became readable minus time it happened. Longest = the worst seen in 30 days.

## 1. Results and proposed waiting times

"Wait" means: only after this long may an agent say "nothing happened in that period".

| Source | Typical | 95 of 100 within | Longest seen | Proposed wait |
|---|---|---|---|---|
| Sign-ins by people | 2 min | 3 min | 32 min | 1 h |
| Background sign-ins | 2 min | 3 min | 12.7 h | 26 h |
| App sign-ins | 2 min | 3 min | 12.3 h | 26 h |
| Managed identity sign-ins | 2 min | 2 min | 2.5 h | 6 h |
| Entra changes | 6 min | 10 min | 37 min | 2 h |
| Azure changes | 6 min | 9 min | 21 min | 1 h |
| Microsoft 365 activity | 8 min | 11 min | 24.2 h | 48 h |
| Alerts, after being raised | 3 min | 5 min | 6 min | 15 min |
| Incidents | 1 min | 3 min | 8 min | 30 min |
| GitHub audit, through Sentinel | 2 min | 5 min | 15 min | 1 h |
| GitHub audit, read directly | 7 s | 11 s | 12 s | 15 min |
| ERP: task to its helpdesk ticket | under 0.1 s | under 0.1 s | 0.1 s | 1 min |

Typical and 95% values are from 7 days, except alerts, GitHub (30 days) and the ERP (last 40 tasks).
GitHub read directly: 100 events over 15 minutes, checked every 10 seconds, so the true delay is shorter. A short sample, hence the longer wait.
The proposed waits are my numbers. They sit above the longest delay seen, which is not a guarantee.

## 2. What this changed

- **Alerts are often about old activity.** Of 1,923 new alerts in 30 days, 1,210 (63%) arrived more than 26 hours after the activity they describe.
  The design compared activity times, so such an alert would not have put newer readings in doubt. Fixed: the time the alert was raised now counts.
- **Five log tables show only 90 days,** not 365: `SigninLogs`, `AuditLogs`, `AzureActivity`, `SecurityAlert`, `SecurityIncident`.
  They are set to 90 days searchable and 730 days in total, so older rows need a separate archive search. An agent must answer "unknown" past 90 days, not "none".

## 3. Not measured

| Gap | How to close it |
|---|---|
| How soon a changed right shows in a reading | Watch the next real PIM activation. No test change needed |
| Entra read directly, without Sentinel | The newest rows were 5 and 12 minutes old, which only gives a rough idea |
| Whether ERP security incidents arrive late | My ERP access could not confirm it can see them all |
