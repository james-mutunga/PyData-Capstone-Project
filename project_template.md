1. What is the problem you are solving?
> Businesses or your audience care about problems. Make the problem clear and relatable

**Upcountry in Kenya, almost no one has home internet.** Only 0.6% of rural households have a fixed connection, so mobile data *is* how people get online.

**That gets expensive and confusing.** Bundles come in dozens of sizes and lengths. Short ones, like 1-hour bundles, feel cheap but may cost far more per GB. The cheapest network isn't always the one that works where you are. A MiFi router could save money over time, but it costs money up front, and it's not obvious which network to pick.

**This project compares Safaricom and Airtel** (bundles and MiFi) on cost per GB, total cost over a stay (a week, a month, three months) and 4G coverage by county, so people can choose what fits their situation.

*(Rewritten 18 Dec 2026. Earlier version assumed people have home Wi-Fi that fails; research showed most rural homes have no fixed internet at all.)*

2. What tools did you use?
> Python? GeoPanadas? Google Big Query?
> Tell your audience how you got the answer,  tools show your capability
> Dive deep in this in your technical article

- **Python, pandas, NumPy**: cleaning the bundle data and calculating price per GB and monthly cost
- **Matplotlib**: charts comparing the two networks
- **GeoPandas**: mapping 4G towers by county (Kenya county shapefile + OpenCelliD tower data)
- **Jupyter Notebook**: the full analysis, step by step
- **Streamlit**: an interactive app with a slider for your own monthly data need, deployed on Streamlit Community Cloud

3. What insights did you or do you want to discover?/ What Solutions do you want to offer? Do People even need these solutions?
> Don’t just say “dashboard done.”
> Share the “aha!” moments, they matter more that the visuals

**The idea:** the user picks their own situation (how long they'll be upcountry and what they use data for), then sees how each option looks for them, and makes their own decision. I share what I think, but the choice is theirs.

**Questions the project should answer:**
1. Which network should I buy bundles on here, for what I use data for?
2. Is it worth getting a MiFi router, or should I just hotspot my phone?
3. For my stay (e.g. 1 week, 1 month, 3 months), what's the cheapest option that still works?
4. Is it worth getting a **second SIM just for data** while I'm upcountry, or should I stick with my main line?
5. **Why?** Show the trade-offs (price vs coverage and reliability), so people understand the choice, not just the answer.

**Example users:**
- **The visitor:** goes upcountry to see family; uses data for TikTok, Instagram and WhatsApp.
- **The gamer:** plays online games on their phone.
- **The online learner:** takes online courses (e.g. ALX) and needs reliable data for classes.
- **The remote worker:** works from a phone or hotspot all day.

**Scope:** Safaricom and Airtel only. These are the two networks I have SIMs for and real experience with.

**Hunch to check:** most people upcountry just default to Safaricom. Is that true, and is it the best choice for them?

4. How would a business or a community (for Social Impact Projects) benefit from your work?
> Be specific. Think money saved, process improves, better decisions made
> That’s your **real value**

- **Money saved:** people who default to Safaricom without checking may be overpaying for their stay.
- **No more short-bundle trap:** short bundles (e.g. 3 hours) often expire with half the data unused, so you buy again and again. Seeing all the options side by side shows when a longer bundle is cheaper overall.
- **Less waste:** pick a bundle, or a combination of bundles, that fits your budget, your stay and what you actually do online.
- **Fewer frustrations:** know before you travel whether your network works well where you're going.
- **Your choice:** everything is laid out, so you decide based on what you want to do, your budget and how long you need it.

---

## Working notes: rethinking the project (Dec 2026)

### Where the idea came from
- I was between homes, partly staying upcountry in Kitui.
- In Kitui I kept choosing Airtel bundles for hotspotting and browsing. That made me think Airtel gives better value for money.
- This is my own experience, so it's biased. It's a starting hunch, not a finding.

### My hunches (to test, not facts)
- Airtel bundles are more affordable and give more data for the money.
- Airtel is good for short-term use, but can be unreliable for calls and connection.
- Safaricom costs more, but may be more reliable.

### Angles to explore
- **Who is this for?** People who depend on mobile data: upcountry, between homes, short stays, travellers, maybe foreigners visiting Kenya.
- **The real decision:** not just "Safaricom or Airtel?" but "how do I get good internet where I am, for my situation?"
- **Options:** phone bundles, a portable MiFi router (I have access to a Safaricom 5G MiFi), a home router, fibre.
- **Value is more than price:** monthly cost, device cost up front, coverage where you are, speed, reliability, flexibility if you move.
- **What foreigners use:** tourist SIMs? eSIMs? Unknown, needs research.
- **The goal:** show people the options for their situation and let them pick. Not crown a winner.
- **The old method:** comparing only same-price bundles may have been too narrow.

### More angles (to test with data, not claims)
- **"Safaricom are thieves":** people say it, but I won't claim it. The question to test: does Safaricom charge more for the same data, and does better coverage or reliability justify the extra cost?
- **The psychology of bundle pricing (from the networks' side):**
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

### Awareness angle
- While collecting the data, I found many bundles I didn't know existed (hourly, no-expiry, social, 5G, combos, "free" perks).
- **Hunch to test:** many Kenyans don't know all the bundles available or what's in them, so they stick to the few they know.
- **Goal:** help people see the full menu of options, laid out clearly, so they can choose.
- **Important:** this is a snapshot. Prices and bundles change often, so the project must clearly say the data was collected on 14 December 2026.

### Data collected
- `Data/bundles/bundles_raw.csv`: 57 bundles (37 Safaricom, 20 Airtel) from the USSD menus on 14 Dec 2026, with screenshots.
- Some offers may be personalised to my line. Router/MiFi plan prices still to collect from the networks' websites.

### Research for the technical article (18 Dec 2026)
- **Why this problem matters:** a 2023/24 Kenya Housing Survey (Communications Authority + KNBS) found only **0.6% of rural households** have fixed internet, vs **17.3% urban** and about **7% nationally**. About **25% of rural households** have any internet connection, mostly mobile. Source: [Tech-ish summary](https://tech-ish.com/2025/08/12/only-0-6-of-kenyan-rural-homes-have-fixed-internet), [CA/KNBS report](https://www.ca.go.ke/sites/default/files/2025-08/ICT%20Analytical%20Report%20Based%20on%202023-2024%20Kenya%20Housing%20Survey_0.pdf)
- **Mobile vs fixed, June 2026:** 64.3 million mobile data subscriptions vs 2.84 million fixed internet subscriptions (Communications Authority). Source: [Business Radar](https://businessradar.co.ke/?p=17350)
- **My own story:** our upcountry home has Safaricom fibre, but it never really reached the house, so we use a MiFi router. When power or Wi-Fi fails, I buy 1-hour bundles (usually Airtel, to save money). I'm the rare case with fixed internet, and it still wasn't enough.
