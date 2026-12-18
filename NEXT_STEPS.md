# Next steps: the plan (updated 18 Dec 2026)

**What to do, in order.** Ideas and research for the article live in [NOTES.md](NOTES.md). The problem, questions and app idea live in [project_template.md](project_template.md).

**The project:** Is Safaricom really the better option for people who rely on mobile data (mostly in rural Kenya, with no home internet), and how close does Airtel come on value?

**One project, one repo, one app.** The old notebook (`Data-bundles.ipynb`, October data) stays as a record of where I started. The new analysis goes in a new notebook; the app is rebuilt around it.

---

## Stage 1: Finish the data
- [x] 14 Dec USSD screenshots saved in `Data/bundles/screenshots/` (39 menus, cropped to remove personal details)
- [x] Checked the two unclear bundles (18 Dec): both last **7 days**. Safaricom KES 50 = 400 MB + free 200 MB YouTube until midnight; Airtel KES 50 = 500 MB + WhatsApp. (Safaricom's may be the same bundle as the KES 50 weekly one: check when cleaning.)
- [ ] Collect MiFi prices from the official Safaricom and Airtel websites (no fibre: it rarely reaches rural homes, and we have no data on where it does):
  - the device price
  - which data it uses: normal phone bundles (already collected), or its own plans (e.g. unlimited monthly, priced by speed)
- [ ] Optional: screenshot one menu on my mom's phone to see if her bundles match mine

## Stage 2: The new notebook, phase by phase (CRISP-DM)
1. [ ] **Business understanding:** the main question, the decision it supports, and the hypothesis (already written in `project_template.md` Q3)
2. [ ] **Data understanding:** for each source (bundles, MiFi prices, towers, counties): shape, column types, missing values (`.info()`, `.describe()`), averages and spread, and at least one distribution plot, described (skewed? normal?)
3. [ ] **Data preparation:** clean the bundles (GB, KES per GB, validity in days), say why for every cleaning step, join towers to counties with **row counts before and after**, use all generations (2G–5G) so the joined data reaches **10,000+ rows**
4. [ ] **Modelling:** one correlation or probability, using columns from more than one source (e.g. price vs coverage)
5. [ ] **Evaluation:** 3 hypothesis tests (2 core tests + 1 A/B-style comparison), each with H0/H1, the statistic, the p-value, reject or not at 0.05, what the p-value does *not* mean, and no causation claims
6. [ ] **Deployment:** clear, labelled charts a non-technical person can read, each with a line on why that chart type

## Stage 3: Rebuild the app
- [ ] The "bundle check-up" questionnaire (see `project_template.md` Q3)
- [ ] The key charts from the notebook, with filters where they help
- [ ] Say clearly that the data was collected on 14 Dec 2026, on my lines

## Stage 4: Project hygiene
- [ ] Set up the project with **uv** (`pyproject.toml` + `uv.lock`), replacing `requirements.txt`
- [ ] Update the README: the question, findings, and links to all four deliverables

## Stage 5: Share it
- [ ] Slides: one per CRISP-DM phase
- [ ] Article on Medium or Substack, for a general reader (material in `NOTES.md`)
- [ ] Add the slides and article links to the README

---

## Already done
- Real data, not Kaggle (USSD bundles, OpenCelliD towers, county map)
- A real join (towers to counties) and engineered columns (price per GB, towers per 1,000 km²)
- Live app: https://safaricom-vs-airtel.streamlit.app/ (old version)
- Bias section ("I am pro-Airtel")
- Problem statement, questions, hypothesis, bundle check-up idea and benefits (`project_template.md`, 18 Dec)
- 57 bundles collected from USSD on 14 Dec 2026 (`Data/bundles/bundles_raw.csv`)

## Teacher feedback to carry forward
- Practise data storytelling; keep doing real-world projects.
- Explain each chart: say *why* that chart type was chosen.
- Use colour or emphasis so the key result stands out.
- Keep the interactivity (it was praised), and add filters where they help.
- Peer notes: say clearly which factors are compared, consider coverage, speed, reliability and what users prioritise, give background on the networks, and let users pick.
