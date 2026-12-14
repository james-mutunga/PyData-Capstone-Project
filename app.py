# ---------------------------------------------------------------
# Safaricom vs Airtel — Streamlit app
# Tab 1: Price per GB + head-to-head (measures 1 and 2)
# Tab 2: Cost for a real person + price per GB used (measures 3 and 4)
# Tab 3: Coverage
# Tab 4: Context
# ---------------------------------------------------------------

import streamlit as st
import pandas as pd
import numpy as np
import geopandas as gpd
import matplotlib.pyplot as plt

# --- Chart style: match the dark theme ---
plt.rcParams.update({
    "figure.facecolor": "none",       # transparent, so the app's dark background shows through
    "axes.facecolor": "none",
    "text.color": "#E6E8EB",          # titles and bar labels
    "axes.labelcolor": "#E6E8EB",     # axis labels
    "xtick.color": "#E6E8EB",         # tick labels
    "ytick.color": "#E6E8EB",
    "axes.edgecolor": "#8B95A5",      # chart borders (spines)
    "legend.facecolor": "#1C2230",    # legend box
    "legend.edgecolor": "#8B95A5",
})

st.set_page_config(page_title="Safaricom vs Airtel", page_icon="📶", layout="wide")
st.title("📶 Safaricom vs Airtel: Which gives better value for mobile data?")

# --- The bundles dataset ---
bundles = pd.DataFrame([
    ["Safaricom", "Sh99=1.5GB+40SMS+BAZE,24hrs",   99,  1.5, "daily"],
    ["Safaricom", "Sh99=1.1GB+Free YouTube 7day",  99,  1.1, "weekly"],
    ["Safaricom", "Sh250=3.2GB+Free YouTube 7day", 250, 3.2, "weekly"],
    ["Safaricom", "Sh500=11GB+Free YouTube 7day",  500, 11, "weekly"],
    ["Safaricom", "Sh250=2.5GB 30day",             250,  2.5, "monthly"],
    ["Safaricom", "Sh500=7GB+WhatsApp 30day",      500,  7, "monthly"],
    ["Safaricom", "Sh1000=21GB+WhatsApp 30day",   1000, 21, "monthly"],
    ["Safaricom", "Sh2000=45GB+WhatsApp 30day",   2000, 45, "monthly"],
    ["Airtel", "2.4GB+WhatsApp @99",      99,  2.4, "daily"],
    ["Airtel", "1.5GB+WhatsApp @100,7days",  100,  1.5, "weekly"],
    ["Airtel", "5GB+WhatsApp @250,7days",    250,  5, "weekly"],
    ["Airtel", "12GB+WhatsApp @500,7days",   500, 12, "weekly"],
    ["Airtel", "3GB @250",     250,  3, "monthly"],
    ["Airtel", "8GB @500",     500,  8, "monthly"],
    ["Airtel", "25GB @1000",  1000, 25, "monthly"],
    ["Airtel", "55GB @2000",  2000, 55, "monthly"],
], columns=["provider", "bundle_name", "price_kes", "data_gb", "validity"])

bundles["price_per_gb"] = (bundles["price_kes"] / bundles["data_gb"]).round(2)
validity_days = {"daily": 1, "weekly": 7, "monthly": 30}
bundles["validity_days"] = bundles["validity"].map(validity_days)

# ---------------------------------------------------------------
# Coverage data — cached so it loads once
# ---------------------------------------------------------------
@st.cache_data
def load_coverage():
    counties = gpd.read_file("Data/kenyan-counties/County.shp")
    counties = counties.to_crs("EPSG:4326")
    county_col = "COUNTY"

    cols = ["radio", "mcc", "net", "area", "cell", "unit", "lon", "lat",
            "range", "samples", "changeable", "created", "updated", "averageSignal"]
    chunks = []
    for chunk in pd.read_csv("Data/kenyan-counties/639.csv.gz", header=None, names=cols,
                             usecols=["radio", "mcc", "net", "lon", "lat"],
                             chunksize=1_000_000):
        keep = chunk[(chunk["mcc"] == 639) & (chunk["radio"] == "LTE")]
        chunks.append(keep)
    towers = pd.concat(chunks, ignore_index=True)
    towers["provider"] = towers["net"].map({2: "Safaricom", 3: "Airtel"})
    towers = towers.dropna(subset=["provider"])

    tower_points = gpd.GeoDataFrame(
        towers,
        geometry=gpd.points_from_xy(towers["lon"], towers["lat"]),
        crs="EPSG:4326",
    )
    joined = gpd.sjoin(tower_points, counties[[county_col, "geometry"]],
                       how="inner", predicate="within")
    tower_counts = joined.groupby([county_col, "provider"]).size().unstack(fill_value=0)
    tower_counts = tower_counts.reindex(counties[county_col].unique(), fill_value=0)
    tower_counts = tower_counts[["Safaricom", "Airtel"]]

    counties["area_km2"] = counties.to_crs("EPSG:6933").area / 1_000_000
    coverage = counties.merge(tower_counts, left_on=county_col, right_index=True)
    for name in ["Safaricom", "Airtel"]:
        coverage[f"{name}_per_1000km2"] = (coverage[name] / coverage["area_km2"] * 1000).round(2)
    coverage["total_towers"] = coverage["Safaricom"] + coverage["Airtel"]

    return coverage, county_col

# ---------------------------------------------------------------
# KPI row — headline numbers, shown above the tabs
# ---------------------------------------------------------------
coverage, county_col = load_coverage()   # cached, so the Coverage tab reuses this

cheapest_overall = bundles.loc[bundles["price_per_gb"].idxmin()]
avg_per_gb = bundles.groupby("provider")["price_per_gb"].mean()
total_towers = coverage[["Safaricom", "Airtel"]].sum()
saf_leads = (coverage["Safaricom"] > coverage["Airtel"]).sum()

with st.container(horizontal=True):
    st.metric("Cheapest price per GB", f"KES {cheapest_overall['price_per_gb']:.2f}",
              border=True,
              help=f"{cheapest_overall['provider']}: {cheapest_overall['bundle_name']}")
    st.metric("Average price per GB",
              f"Saf {avg_per_gb['Safaricom']:.0f} · Airtel {avg_per_gb['Airtel']:.0f}",
              border=True, help="Average KES per GB across the 16 bundles compared")
    st.metric("4G towers found",
              f"Saf {total_towers['Safaricom']:,} · Airtel {total_towers['Airtel']:,}",
              border=True, help="LTE towers from OpenCelliD, matched to Kenya's 47 counties")
    st.metric("Counties where Safaricom has more towers",
              f"{saf_leads} of {len(coverage)}", border=True)

# --- Tabs ---
tab_intro, tab_process, tab1, tab2, tab3, tab4, tab_conclusion = st.tabs(
    ["Intro", "Process & data", "Price per GB", "Cost for a real person", "Coverage", "Context",
     "Conclusion"])

# ---------------------------------------------------------------
# Intro tab — problem, objectives, who it's for
# ---------------------------------------------------------------
with tab_intro:
    st.info("**Problem statement:** Mobile data is a daily expense for most Kenyans. Safaricom and "
            "Airtel both advertise bigger bundles for the same price, so it's hard to tell which one "
            "actually gives better value.")
    st.markdown("""
This project compares their daily, weekly and monthly bundles by **price per GB** and
**4G coverage**, so people can pick the network that suits them.
    """)

    st.header("My objectives")
    st.markdown("""
I answer the question in three parts:

1. **At each price, which network gives more data?**
2. **For a real person, which network costs less per month?**
3. **Which network has better 4G coverage where people live?**
    """)

    st.header("Who is this for?")
    st.write("Two Kenyans who depend on mobile data every day because they have no WiFi. "
             "Both have an Airtel SIM and a Safaricom SIM, so they can choose either network.")
    col1, col2 = st.columns(2, border=True)
    with col1:
        st.subheader("The remote worker")
        st.markdown("A heavier user, about **59 GB a month**. Works from a phone or hotspot, upcountry.")
    with col2:
        st.subheader("The online student")
        st.markdown("A lighter user, about **23 GB a month**. Learns online, also upcountry.")

    st.markdown("""
**How they benefit:**

- **Money saved:** a remote worker or student can save up to KES 1,000 a month by choosing the right network and bundle.
- **Better decisions:** the app lets each person enter their own data need and see the cheapest option, instead of trusting adverts.
- **Fair choice:** the goal isn't to crown a winner, but to show the facts so people can choose what fits where they live.
    """)

    st.header("What I compared, and what I didn't")
    col1, col2 = st.columns(2, border=True)
    with col1:
        st.markdown("**Compared**\n\n- Price (per GB, and per month)\n- 4G coverage (towers per county)")
    with col2:
        st.markdown("**Not compared**\n\n- Speed\n- Reliability\n- Customer experience")

# ---------------------------------------------------------------
# Process & data tab — sources, the bundles, method, tools, limits
# ---------------------------------------------------------------
with tab_process:
    st.header("How I built this project")
    st.markdown("To answer the three questions, I followed **four steps**:")

    steps = [
        ("01 · Collect", "I checked bundle prices on `*544#` for both networks (11 October 2026) "
                         "and picked **16 bundles** that share a price."),
        ("02 · Calculate", "With **pandas** and **NumPy**, I worked out the price per GB and the "
                           "cheapest way to cover 30 days."),
        ("03 · Map", "With **GeoPandas**, I matched **OpenCelliD** 4G towers to Kenya's 47 counties "
                     "and counted towers per 1,000 km²."),
        ("04 · Build", "I did the full analysis in a **Jupyter** notebook, with **Matplotlib** charts, "
                       "then built this **Streamlit** app."),
    ]
    for column, (title, text) in zip(st.columns(4), steps):
        with column:
            with st.container(border=True, height="stretch"):
                st.markdown(f"**{title}**")
                st.markdown(text)

    st.header("The data")
    st.subheader("Data sources")
    st.markdown("""
| Data | Source |
|------|--------|
| **Bundle prices** | USSD code `*544#` for both networks, as of 11 October 2026 |
| **County boundaries** | Kenya county shapefile (47 counties) |
| **4G tower locations** | OpenCelliD (opencellid.org), Kenya file (country code 639) |
| **Context data** | Communications Authority of Kenya, Q2 2025/26 Sector Statistics Report (December 2025) |
    """)

    st.subheader("The bundles")
    st.write("16 bundles, 8 per network. I chose bundles that share a price (e.g. both KES 250 "
             "weekly bundles) so the comparison is fair. I left out one-off promotional bundles.")
    st.dataframe(bundles[["provider", "bundle_name", "price_kes", "data_gb", "validity"]],
                 hide_index=True, width="stretch")

    st.header("My measures")
    st.markdown("""
I use **four main measures**, then look at coverage separately, because a cheap bundle is
useless without signal.

| # | Measure | Question it answers | How I calculate it | Where in the app |
|---|---------|---------------------|--------------------|------------------|
| 1 | **Price per GB** | How much does each GB cost? | Price in KES ÷ data in GB | Price per GB tab |
| 2 | **Head-to-head** | At the same price, who gives more? | Airtel's GB ÷ Safaricom's GB − 1 | Price per GB tab |
| 3 | **Cost to cover the month** | What's the cheapest way to cover 30 days? | Bundles needed to cover both 30 days and the data need | Cost for a real person tab |
| 4 | **Price per GB actually used** | What if you don't use all the data? | Total cost ÷ GB needed | Cost for a real person tab |
| + | **Coverage** | Where does each network have 4G towers? | LTE towers per county, per 1,000 km² | Coverage tab |
    """)
    st.caption("All four measures and coverage are in this app. The notebook has the full "
               "working behind each one.")

    st.header("Limits")
    st.markdown("""
- 16 bundles, one day's prices, 4G only
- Usage needs are estimates, not measurements
- Counties with no towers found are probably data gaps, not places without signal
- Not everyone has a 4G smartphone (see the **Context** tab)
    """)

# ---------------------------------------------------------------
# Tab 1 — Price per GB
# ---------------------------------------------------------------
with tab1:
    st.header("Price per GB")
    st.write("How much does each GB cost? Lower is better.")
    st.caption("How I calculate it: price in KES ÷ data in GB. Source: `*544#`, 11 October 2026.")

    findings = [
        ("1. Airtel is cheaper in every tier",
         "Airtel costs less per GB in **all 8** price tiers: daily, weekly and monthly."),
        ("2. The gap is widest on small bundles",
         "Daily KES 99: **KES 66.00/GB** on Safaricom vs **KES 41.25/GB** on Airtel. "
         "The gap is narrowest on the KES 500 weekly and KES 2,000 monthly bundles."),
        ("3. Same price, more data",
         "At the same price, Airtel gives **9–60% more data**. "
         "Biggest: daily KES 99 (2.4 GB vs 1.5 GB). Smallest: weekly KES 500 (12 GB vs 11 GB)."),
    ]
    for column, (title, text) in zip(st.columns(3), findings):
        with column:
            with st.container(border=True, height="stretch"):
                st.markdown(f"**{title}**")
                st.markdown(text)

    st.subheader("Compare the bundles")

    validity_choice = st.selectbox("Choose a validity:", ["daily", "weekly", "monthly"],
                                    filter_mode=None)
    filtered = (bundles[bundles["validity"] == validity_choice]
                .sort_values("price_per_gb").reset_index(drop=True))

    col1, col2 = st.columns([2, 1])
    with col1:
        fig, ax = plt.subplots(figsize=(8, 5))
        colors = ["green" if p == "Safaricom" else "red" for p in filtered["provider"]]
        bars = ax.barh(filtered["bundle_name"], filtered["price_per_gb"], color=colors)
        ax.bar_label(bars, labels=[f"KES {v}" for v in filtered["price_per_gb"]], padding=3)
        ax.set_xlabel("Price per GB (KES)")
        ax.invert_yaxis()
        ax.set_title(f"{validity_choice.title()} bundles — price per GB")
        st.pyplot(fig)

    with col2:
        st.write("**Full table**")
        st.dataframe(filtered[["provider", "bundle_name", "price_kes", "data_gb", "price_per_gb"]],
                     hide_index=True, width="stretch")

    cheapest = filtered.iloc[0]
    st.success(f"Cheapest: **{cheapest['provider']} — {cheapest['bundle_name']}** "
               f"at **KES {cheapest['price_per_gb']} per GB**.")

    # --- Measure 2: Head-to-head ---
    st.subheader("Head-to-head: at the same price, who gives more?")
    st.caption("How I calculate it: Airtel's GB ÷ Safaricom's GB − 1. "
               "Airtel's KES 100 weekly bundle is treated as the same tier as Safaricom's KES 99.")

    tiers = bundles.copy()
    tiers["price_tier"] = tiers["price_kes"].replace(100, 99)
    h2h = (tiers[tiers["validity"] == validity_choice]
           .pivot_table(index="price_tier", columns="provider", values="data_gb")
           [["Safaricom", "Airtel"]])
    h2h["Airtel extra (%)"] = ((h2h["Airtel"] / h2h["Safaricom"] - 1) * 100).round(1)

    col1, col2 = st.columns([2, 1])
    with col1:
        fig, ax = plt.subplots(figsize=(8, 4))
        x = np.arange(len(h2h))
        ax.bar(x - 0.2, h2h["Safaricom"], width=0.4, color="green", label="Safaricom")
        ax.bar(x + 0.2, h2h["Airtel"], width=0.4, color="red", label="Airtel")
        ax.set_xticks(x, [f"KES {p:,.0f}" for p in h2h.index])
        ax.set_ylabel("Data you get (GB)")
        ax.set_title(f"{validity_choice.title()} bundles — data at the same price")
        ax.legend()
        st.pyplot(fig)

    with col2:
        st.write("**Same price, side by side**")
        table = h2h.reset_index().rename(columns={"price_tier": "Price (KES)",
                                                  "Safaricom": "Safaricom (GB)",
                                                  "Airtel": "Airtel (GB)"})
        st.dataframe(table, hide_index=True, width="stretch")

    st.info(f"For {validity_choice} bundles, Airtel gives **{h2h['Airtel extra (%)'].min():g}–"
            f"{h2h['Airtel extra (%)'].max():g}% more data** at the same price."
            if len(h2h) > 1 else
            f"For {validity_choice} bundles, Airtel gives **{h2h['Airtel extra (%)'].iloc[0]:g}% "
            f"more data** at the same price.")

# ---------------------------------------------------------------
# Tab 2 — Cost for a real person
# ---------------------------------------------------------------
with tab2:
    st.header("Cost for a real person")
    st.write("Move the slider to your monthly data need. The app works out "
             "the cheapest way each network can cover 30 days for that need.")
    st.caption("How I calculate it: for each bundle, how many you'd need to buy to cover both "
               "30 days and your data need. Usage needs are estimates, not measurements.")

    findings = [
        ("1. Airtel is cheaper for both people",
         "**Remote worker (59 GB):** KES 3,000 vs KES 2,500, Airtel saves **KES 500 (17%)**.\n\n"
         "**Online student (23 GB):** KES 2,000 vs KES 1,000, Airtel saves **KES 1,000 (50%)**."),
        ("2. Why the student saves more",
         "Safaricom's cheapest monthly bundle that covers 23 GB is **45 GB**, nearly double what "
         "they need. Airtel's **25 GB** bundle is a much closer fit, so less money is wasted."),
        ("3. Paying for data you don't use",
         "On Safaricom, the student pays **KES 86.96 per GB actually used**, vs **KES 43.48** "
         "on Airtel, because almost half the data goes unused."),
    ]
    for column, (title, text) in zip(st.columns(3), findings):
        with column:
            with st.container(border=True, height="stretch"):
                st.markdown(f"**{title}**")
                st.markdown(text)

    st.subheader("Try your own data need")
    st.caption("Tip: 59 GB is the remote worker, 23 GB is the online student.")

    need_gb = st.slider("Your monthly data need (GB):", min_value=5, max_value=90, value=59, step=1)

    def cost_to_cover(need):
        df = bundles.copy()
        # The minimum number of bundles to cover 30 days of access.
        df["min_bundles_for_days"] = np.ceil(30 / df["validity_days"]).astype(int)
        # The number of bundles you'd need to cover the data need.
        df["bundles_for_data"] = np.ceil(need / df["data_gb"]).astype(int)
        # Start from the minimum to cover 30 days.
        df["bundles_needed"] = df["min_bundles_for_days"]
        df["total_cost"] = df["bundles_needed"] * df["price_kes"]
        df["total_gb"] = (df["bundles_needed"] * df["data_gb"]).round(1)

        # If the min bundles don't cover the data need, add more bundles,
        # but only up to one extra validity period past 30 days.
        def try_extend(row):
            bundles = row["bundles_needed"]
            max_bundles = np.ceil((30 + row["validity_days"]) / row["validity_days"])
            while bundles * row["data_gb"] < need and bundles < max_bundles:
                bundles += 1
            if bundles * row["data_gb"] < need:
                return np.nan
            return bundles

        df["bundles_needed"] = df.apply(try_extend, axis=1)
        df = df.dropna(subset=["bundles_needed"])
        df["bundles_needed"] = df["bundles_needed"].astype(int)
        df["total_cost"] = df["bundles_needed"] * df["price_kes"]
        df["total_gb"] = (df["bundles_needed"] * df["data_gb"]).round(1)
        return df

    df = cost_to_cover(need_gb)
    best = (df.sort_values(["total_cost", "total_gb"], ascending=[True, False])
              .groupby("provider").first().loc[["Safaricom", "Airtel"]])

    # Show which bundle is used
    st.write("**Cheapest option per network:**")

    col1, col2 = st.columns(2)
    with col1:
        st.metric("Safaricom", f"KES {best.loc['Safaricom', 'total_cost']:,.0f}",
                  f"{best.loc['Safaricom', 'total_gb']:.0f} GB")
        st.caption(f"{int(best.loc['Safaricom', 'bundles_needed'])} × "
                   f"{best.loc['Safaricom', 'bundle_name']}")
    with col2:
        st.metric("Airtel", f"KES {best.loc['Airtel', 'total_cost']:,.0f}",
                  f"{best.loc['Airtel', 'total_gb']:.0f} GB")
        st.caption(f"{int(best.loc['Airtel', 'bundles_needed'])} × "
                   f"{best.loc['Airtel', 'bundle_name']}")

    # Chart
    fig, ax = plt.subplots(figsize=(8, 4))
    bars = ax.bar(best.index, best["total_cost"], color=["green", "red"])
    ax.bar_label(bars, labels=[f"KES {c:,.0f}\n{g:.0f} GB"
                               for c, g in zip(best["total_cost"], best["total_gb"])])
    ax.set_ylabel("Cheapest cost for 30 days (KES)")
    ax.set_title(f"Cost to cover {need_gb} GB a month")
    ax.margins(y=0.2)
    st.pyplot(fig)

    gap = best.loc["Safaricom", "total_cost"] - best.loc["Airtel", "total_cost"]
    if gap > 0:
        st.success(f"Airtel is cheaper by **KES {gap:,.0f}** for {need_gb} GB a month.")
    elif gap < 0:
        st.success(f"Safaricom is cheaper by **KES {-gap:,.0f}** for {need_gb} GB a month.")
    else:
        st.info("Both networks cost the same for this need.")

    # --- Measure 4: Price per GB actually used ---
    st.subheader("Price per GB actually used")
    st.caption("How I calculate it: total cost ÷ the GB you need. Bundles often give more than "
               "you need, so the price per GB you actually use is higher than the advertised one.")

    col1, col2 = st.columns(2)
    for column, provider in zip([col1, col2], ["Safaricom", "Airtel"]):
        cost = best.loc[provider, "total_cost"]
        bought = best.loc[provider, "total_gb"]
        with column:
            st.metric(f"{provider}: per GB used", f"KES {cost / need_gb:,.2f}",
                      f"KES {cost / bought:,.2f} per GB bought", delta_color="off")
            st.caption(f"Buys {bought:.0f} GB, uses {need_gb} GB "
                       f"({max(bought - need_gb, 0):.0f} GB unused)")

# ---------------------------------------------------------------
# Tab 3 — Coverage
# ---------------------------------------------------------------
with tab3:
    st.header("Coverage: where does each network have 4G towers?")
    st.write("Price is only half of value for money. A cheap bundle is no use if there is no signal.")
    st.caption("How I calculate it: 4G (LTE) towers from OpenCelliD, matched to each county with a "
               "spatial join, then divided by county area (equal-area projection) for towers per 1,000 km².")

    findings = [
        ("1. Safaricom reaches more counties",
         "Safaricom has 4G towers in **34 of 47 counties**. Airtel has them in **25**."),
        ("2. Safaricom has more towers almost everywhere",
         "Safaricom has more towers in **32 counties**. Airtel has more in only **2**."),
        ("3. Some gaps are in the data",
         "**13 counties** have no towers found for either network. These are probably gaps in "
         "the data, not places without signal."),
    ]
    for column, (title, text) in zip(st.columns(3), findings):
        with column:
            with st.container(border=True, height="stretch"):
                st.markdown(f"**{title}**")
                st.markdown(text)

    st.subheader("The maps")
    st.write("Darker means more towers per 1,000 km². Green is Safaricom, red is Airtel.")

    coverage, county_col = load_coverage()

    both = pd.concat([coverage["Safaricom_per_1000km2"], coverage["Airtel_per_1000km2"]])
    top = np.percentile(both, 90)

    fig, axes = plt.subplots(1, 2, figsize=(12, 6))
    coverage.plot(column="Safaricom_per_1000km2", cmap="Greens", vmin=0, vmax=top,
                  legend=True, edgecolor="grey", linewidth=0.3, ax=axes[0])
    axes[0].set_title("Safaricom: 4G towers per 1,000 km²")
    coverage.plot(column="Airtel_per_1000km2", cmap="Reds", vmin=0, vmax=top,
                  legend=True, edgecolor="grey", linewidth=0.3, ax=axes[1])
    axes[1].set_title("Airtel: 4G towers per 1,000 km²")
    for ax in axes:
        ax.axis("off")
    st.pyplot(fig)

    st.subheader("Look up a county")
    county_choice = st.selectbox("Pick a county:",
                                 sorted(coverage[county_col].unique()),
                                 filter_mode=None)
    row = coverage[coverage[county_col] == county_choice].iloc[0]

    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Safaricom towers", int(row["Safaricom"]))
    with col2:
        st.metric("Airtel towers", int(row["Airtel"]))
    with col3:
        if row["Safaricom"] > row["Airtel"]:
            st.metric("Who has more", "Safaricom")
        elif row["Airtel"] > row["Safaricom"]:
            st.metric("Who has more", "Airtel")
        else:
            st.metric("Who has more", "Equal")

    st.subheader("Top 15 counties by total towers")
    top15 = coverage.nlargest(15, "total_towers").set_index(county_col)[["Safaricom", "Airtel"]]

    fig2, ax2 = plt.subplots(figsize=(8, 6))
    top15.plot(kind="barh", color=["green", "red"], ax=ax2)
    ax2.invert_yaxis()
    ax2.set_xlabel("4G towers found")
    ax2.set_ylabel("")
    ax2.set_title("Top 15 counties by 4G towers")
    st.pyplot(fig2)

# ---------------------------------------------------------------
# Tab 4 — Context
# ---------------------------------------------------------------
with tab4:
    st.header("Context: who this analysis is for, and who it isn't")
    st.write("Everything in this app assumes one kind of user: someone with a **4G smartphone** "
             "who can buy data bundles from `*544#`. This tab looks at who is left out of the analysis.")

    st.subheader("My bias")
    st.markdown("""
**I am pro-Airtel.** I use Airtel personally and it works well where I live. I also find Safaricom's
bundles overpriced — I'd rather get more data on Airtel for the same money. That's a preference,
not a fact.

Where it might have shown up: the bundles I picked, how I framed the results, and which network
I present as the winner.

What I did to limit it:

- I picked bundles that **cost the same on both networks**, so the only difference is what you get for your money.
- I left out one-off promotional bundles — they change too often to compare fairly.
- All the calculations are in the notebook, so you can check them.
    """)

    st.subheader("Device access in Kenya")
    st.markdown("""
Almost every Kenyan household has a mobile phone:

- **93.8%** own at least one mobile phone
- **95.8%** use at least one mobile phone

But **owning a phone is not the same as owning a smartphone**. As of December 2025, Kenya had
**78.3 million mobile phones** on its networks:

- **48.7 million smartphones**
- **29.6 million feature phones**

Only about **62%** of phones are smartphones — the kind this analysis assumes.

**Source:** Communications Authority of Kenya, Q2 2025/26 Sector Statistics Report (December 2025).
    """)

    st.subheader("Network generation: not everyone is on 4G")
    st.markdown("""
As of December 2025, Kenya's mobile data subscriptions were:

| Network | Subscriptions | Share |
|---------|---------------|-------|
| **4G** | 44.2 million | 71.2% |
| **2G** | 10.4 million | 16.8% |
| **3G** | 5.7 million | 9.1% |
| **5G** | 1.7 million | 2.8% |

4G is the clear majority — but more than **16 million people** are still on 2G or 3G. Many of them
live in rural areas, use older phones, or buy smaller bundles.
    """)

    st.subheader("County bias: the digital divide")
    st.markdown("""
Even among people with 4G smartphones, the experience is not the same across Kenya. The most
underserved counties are in the north and northeast.

**Lowest internet usage** (share of households):

| County | Households using internet |
|--------|---------------------------|
| West Pokot | 9.1% |
| Turkana | 12.7% |
| Tana River | 15.5% |
| Marsabit | 16.3% |
| Garissa | 16.5% |

Compare to: **Nairobi at 64.7%**. That's about **7 times** higher.
    """)

    st.subheader("What this means for my analysis")
    st.markdown("""
My findings apply most directly to **one kind of user**: someone with a 4G smartphone, with
coverage where they live, buying standard daily, weekly, or monthly bundles.

For everyone else, the picture is more complicated:

- **Feature phone users** (about 29.6 million) can't use these bundles the same way.
- **2G and 3G users** (about 16 million) buy smaller bundles and use less data.
- **People in underserved counties** pay the same prices but may get worse signal.

So when I say "Airtel gives more data per shilling," that's true for the bundles I compared and
the users I assumed. It isn't automatically true for every Kenyan.
    """)

# ---------------------------------------------------------------
# Conclusion tab — what does this tell us?
# ---------------------------------------------------------------
with tab_conclusion:
    st.header("So, what does this tell us?")
    st.markdown("### Airtel wins on price. Safaricom wins on coverage.")

    col1, col2 = st.columns(2)
    with col1:
        with st.container(border=True):
            st.markdown("**1. Price per GB: Airtel is cheaper in every tier**")
            st.markdown("Airtel gives **9–60% more data** at the same price.")
    with col2:
        with st.container(border=True):
            st.markdown("**2. Cost for a real person: Airtel saves money every month**")
            st.markdown("Airtel costs **KES 500–1,000 less** per month to cover a real person's needs.")
    col3, col4 = st.columns(2)
    with col3:
        with st.container(border=True):
            st.markdown("**3. Coverage: Safaricom reaches more of Kenya**")
            st.markdown("4G towers in **34 of 47 counties**, compared to Airtel's **25**. "
                        "More towers in **32 counties**, compared to Airtel's **2**.")
    with col4:
        with st.container(border=True):
            st.markdown("**4. Context: not everyone fits this picture**")
            st.markdown("Feature phone users, 2G/3G users and people in underserved counties "
                        "may not get the same value from these bundles.")

    st.info("**The real answer: it depends on where you live and who you are.**\n\n"
            "- If you have good Airtel signal and a 4G smartphone, Airtel gives you better value.\n"
            "- If you live in a county where Airtel is weak, Safaricom's higher prices buy you coverage.\n"
            "- If you're on a feature phone or an older network, neither of these bundles may fit your needs.")