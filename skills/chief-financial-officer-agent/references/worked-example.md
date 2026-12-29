# Worked example: Company A before opening sign-up

Invented company, invented numbers. It shows one run from inputs to the decision sent to the owner.

## Ask

"We open public sign-up in 10 days. What could it cost us, how long does our cash last and what must we decide?"

## Cost exposure check (short)

| Provider | Limit that matters | Usage now | Capacity before the limit |
|---|---|---|---|
| Email | 20,000 a month included, then $1.10 per 1,000 | 6,000 | about 10,000 exports (measured, n = 30) |
| Model calls | daily spend cap $60 set in the account | $38 a day | about 1.6 times today's load |
| Database | 8 GB on the current plan | 6.9 GB | about 3 weeks at today's growth (planning) |

Safeguards live: rate limit on the API, cap of 20 exports per free account. Not live: bot check on sign-up.

Risk line: sign-ups are bounded only by the rate limit. A script making 1 account a minute uses the email quota in
about 10 days (worst case).

## Unit economics and runway

From `unit-economics-and-runway.md`: cost per active account $1.85, paid plan margin 89.7 percent, net burn $5,250,
runway 16 months (all measured except the plan split).

## Scenarios

Base 268, slow 225, fast 354 paying accounts in month 6 (planning). At slow growth runway stays about 16 months.

## Decision sent

```text
Decision needed: database plan. 6.9 of 8 GB used today. At current growth it is full in about 3 weeks.
(a) ★ Move to the next tier now: $25 a month more; 32 GB; no downtime.
(b) Archive events older than 90 days: $0; frees about 2 GB; one engineer-day.
(c) Hold off | $0 | writes fail when the disk fills, about 3 weeks out.
Risk of ★: adds $300 a year of fixed cost.
Source: provider pricing page and usage page, both read today.
```

The owner answered "(a)". The answer and date went into the finance folder. The bot check gap went to the CTO as a
one-line risk.
