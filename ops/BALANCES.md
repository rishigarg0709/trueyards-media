# Balances (checked 2026-12-03 00:06 IST; runs about every 2 hours and after every image job)

| Service | Status | Left | Per day | Days left | Detail | Fix |
|---|---|---|---|---|---|---|
| Gemini images | OUT | 0 INR | 300 | 4.0 | Google refuses every image: prepaid credits are depleted (HTTP 402) | Top up prepaid credits in Google AI Studio (TrueYards Autopilot project, Billing), then tell any project chat the amount so the estimate resets |
| Cloudflare free images (backup) | OUT |  |  |  | Today's free allowance is used up; resets 05:30 IST | Nothing to pay: it resets at 05:30 IST. Upgrade to Workers Paid only if the backup is needed every day |
| whatsapp | Check |  |  |  | check failed: TimeoutError |  |
| Meta ad account (prepaid) | OK | 14,399 INR | 848 | 17.0 | About INR 14399 left, spending about INR 848 a day | Add prepaid funds in Meta Billing for the TrueYards ad account (FIT ads, Jind ads and the TrueYards boost all draw on it) |
| ElevenLabs voice and music | OK | 55,233 credits | 5000 | 11.0 | 55,233 credits left, resets 2026-12-16 11:59 IST | Buy extra credits or upgrade the ElevenLabs plan, or wait for the monthly reset |
| Apify (trend scan) | OK | 4.78 USD |  |  | USD 0.22 used of USD 5.00 this month | Upgrade the Apify plan or skip the comment mining in the weekly scan until the month resets |

X API prepaid credit has no balance API: check developer.x.com when posts start failing.
Thresholds and Gemini top-ups: config/balances.json.
