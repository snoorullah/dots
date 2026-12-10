# Which numbers matter, and how often do you want to see them?

Type: grilling
Status: resolved
Blocked by: 03, 06, 08

## Question

Tokens, agent time, your time, estimate accuracy, goals hit: which are worth tracking, at what cadence (daily, weekly, monthly calibration), and which ones should change an agent's behaviour automatically.

## Resolution (2026-12-10, the user)

- **Cheap share:** counted both ways; task count leads (the 40% floor is by count), token share shown beside it as a trend.
- **Claude cap:** a fixed cap now, 120M fresh tokens per week (cache reads not counted), a hard stop per ticket 09 with warnings
  at 70/85/95%. Then shadow-measure and lower it as the cheap share rises. Baseline for context: 40-180M fresh/week, so a heavy
  week will hit the stop; raising it is an ask.
- **Daily view:** spend today vs cap (Claude + cloud, with the warning tier); asks shown vs held, with what holding costs;
  blocks plan vs actual; this week's cheap share and escalations (cheap runs that went to Claude or the user).
- **Cadence:** a daily glance at the morning and evening bookends, the weekly review (ticket 10), and a monthly calibration of
  caps and targets.
