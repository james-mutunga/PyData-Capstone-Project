1. What is the problem you are solving?
> Businesses or your audience care about problems. Make the problem clear and relatable

**In rural Kenya, almost no one has home internet.** Only 0.6% of rural households have a fixed connection, so mobile data *is* how people get online.

**That gets expensive and confusing.** Bundles come in dozens of sizes and lengths. Short ones, like 1-hour bundles, feel cheap but may cost far more per GB. The cheapest network isn't always the one that works where you are. A MiFi router could save money over time, but it costs money up front, and it's not obvious which network to pick.

**This project compares Safaricom and Airtel** (bundles and MiFi) on cost per GB, total cost over time (a week, a month, three months) and 4G coverage by county, so people can choose what fits their situation.

*(Rewritten 18 Dec 2026)*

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

**Main question:** Is Safaricom really the better option for people who rely on mobile data, and how close does Airtel come on value?

**Hypothesis (written before the analysis):** Safaricom costs more per GB than Airtel, but its wider coverage makes it the more reliable choice in rural areas.

**Smaller questions:**
1. **Bundle for bundle**, at each length (hourly, daily, weekly, monthly), how does Airtel's price per GB compare with Safaricom's?
2. Over a week, a month or three months, what's cheapest: bundles or a MiFi router?
3. Which network has more coverage by county, across **2G, 3G, 4G and 5G**?
4. Does Safaricom's higher price come with better coverage? *(this tests the hypothesis)*

**Example users (all from my own life):**
- **The visitor:** goes upcountry to see family and spends data on TikTok, Instagram, Snapchat and WhatsApp (me as a kid)
- **The gamer:** plays online games on their phone (also me as a kid)
- **The online learner:** takes online courses like ALX and needs data for classes (me now)
- **The remote worker:** works from a phone or hotspot all day (me, soon)

**Scope:** Safaricom and Airtel only, the two networks I have SIMs for and real experience with. Other networks go in the article as context.

**Options compared:**

| Option | What it is |
|---|---|
| Phone bundles | what most people buy now |
| MiFi | a pocket-sized box with a battery and a SIM inside; uses the same phone bundles |
| Home 4G/5G router | a plug-in box with a SIM inside (Safaricom 4G/5G router, Airtel 5G Smart Connect); uses the network's own home plans |
| ~~Fibre~~ | not covered: a cable into the house, rarely available in rural areas |

**Hunch to check:** most people in rural areas just default to Safaricom. Is that the best choice for them?

**What the app gives back: a "bundle check-up"**

The user answers a few quick questions and gets back three things:
1. **What your habit costs you per month**
2. **The cheapest way to get the same amount of data**
3. **Whether switching is realistic where you are** (only suggest the other network if it has coverage in your county)

| Question | Why we ask |
|---|---|
| Which network do you use? | to know which bundles to compare against |
| Which county are you in? | to check coverage (answer 3) |
| Do you have Wi-Fi where you are? (Yes / Sometimes / No) | shows whether mobile data is their only connection |
| What's your go-to bundle? (pick from a list, or "Other / not listed" and type the price and data) | the price and data of their habit (answer 1) |
| How often do you buy it? (daily / a few times a week / weekly / monthly) | price × times per month = monthly cost (answer 1) |
| What do you use data for? (social media, gaming, classes, work) | a rough idea of how much data they need (answer 2) |

Example: a KES 20 bundle bought 3 times a week = 20 × 3 × about 4.3 weeks = about KES 260 a month.

Note: bundles are as seen on my lines on 14 Dec 2026; other lines may differ. To test: compare one menu (e.g. daily bundles) with screenshots from my mom's phone.

4. How would a business or a community (for Social Impact Projects) benefit from your work?
> Be specific. Think money saved, process improves, better decisions made
> That’s your **real value**

- **Money saved:** people who default to Safaricom without checking may be overpaying.
- **No more short-bundle trap:** short bundles (e.g. 3 hours) often expire with half the data unused, so you buy again and again. Seeing all the options side by side shows when a longer bundle is cheaper overall.
- **Less waste:** pick a bundle, or a combination of bundles, that fits your budget, how long you need data and what you actually do online.
- **Fewer frustrations:** know whether your network works well where you are, or where you're going.
- **For the networks:** Safaricom and Airtel can see where their pricing loses people, e.g. bundles that cost more per GB than the competition, or counties where the cheaper network has no coverage. Big companies may already know this, but it's a clear outside view.
- **Your choice:** everything is laid out, so you decide based on what you want to do, your budget and how long you need it.

*Working notes and research for the article are in [NOTES.md](NOTES.md).*
