# Notes: ideas and research for the article

Things that aren't in the project template but are worth keeping, mostly for the technical article.

## My story (where the idea came from)
- I was between homes, partly staying upcountry in Kitui.
- Our home there has Safaricom fibre, but it never really reached the house, so we use a MiFi router.
- When the power or Wi-Fi fails, I buy 1-hour bundles (e.g. KES 20 for 1 GB, 1 hour), usually Airtel to save money. I'd pick Safaricom if money weren't the issue.
- This is my own experience, so it's biased: a starting point, not a finding.

## Research: why the problem matters (18 Dec 2026)
- A 2023/24 Kenya Housing Survey (Communications Authority + KNBS) found only **0.6% of rural households** have fixed internet, vs **17.3% urban** and about **7% nationally**. About **25% of rural households** have any internet connection, mostly mobile. Sources: [Tech-ish summary](https://tech-ish.com/2025/08/12/only-0-6-of-kenyan-rural-homes-have-fixed-internet), [CA/KNBS report](https://www.ca.go.ke/sites/default/files/2025-08/ICT%20Analytical%20Report%20Based%20on%202023-2024%20Kenya%20Housing%20Survey_0.pdf)
- **Mobile vs fixed, June 2026:** 64.3 million mobile data subscriptions vs 2.84 million fixed internet subscriptions (Communications Authority). Source: [Business Radar](https://businessradar.co.ke/?p=17350)
- "Upcountry" means different places to different people (Kitui is upcountry to me, home to someone else), so the project describes people by their situation instead: **people who rely on mobile data because they have no home internet, mostly in rural Kenya.**

## The psychology of bundle pricing (to test with data, not claim)
- **"Safaricom are thieves":** people say it, but I won't claim it. The project tests whether Safaricom charges more for the same data, and whether coverage justifies it.
- **Menu order / anchoring:** Safaricom's weekly menu lists the KES 999 bundle first. Does showing the most expensive option first make the others feel cheaper?
- **Prices like 99 and 999** instead of 100 and 1,000.
- **Bigger bundles are cheaper per GB**, which nudges people to spend more up front.
- **Short bundles expire fast** (the 3-hour trap), which pushes repeat buying.
- **Free extras** (YouTube, WhatsApp) make a bundle feel like more value.
- **"Until midnight" bundles** (Airtel KES 50 = 1 GB): bought late at night, they last only a few hours.
- **Names that oversell:** Airtel's "UnlimiNET" bundles all show data caps (100–400 MB).
- **Auto-renew offered side by side** with "buy once" (Airtel SMARTA).
- **"Free" perks:** Safaricom Data Plus offers free insurance, 100 MB TikTok/YouTube/Google Maps, games, trivia and Boomplay.
- **Out-of-bundle charges:** Airtel's "Data Manager" may control whether airtime is used for data after a bundle runs out. To check.

## Awareness angle
- While collecting the data, I found many bundles I didn't know existed (hourly, no-expiry, social, 5G, combos, "free" perks).
- **Hunch:** many Kenyans don't know all the bundles available, so they stick to the few they know.
- The data is a snapshot: it must clearly say it was collected on **14 December 2026**.

## To look into
- **Other networks:** who else sells mobile data in Kenya (e.g. Telkom, Equitel, Faiba), how many users they have, whether they offer MiFi, and whether we're sleeping on any of them. Source: Communications Authority sector statistics.
- **Different bundles on different phones:** a friend's phone shows bundles mine doesn't. Test by comparing one menu with screenshots from my mom's phone.
- **Foreigners visiting Kenya:** tourist SIMs, eSIMs? Unknown.

## Data collected
- `Data/bundles/bundles_raw.csv`: 57 bundles (37 Safaricom, 20 Airtel) from the USSD menus on 14 Dec 2026, with screenshots.
- Still to collect: MiFi / router plan prices from the networks' websites.
