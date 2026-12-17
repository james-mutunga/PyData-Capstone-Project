# Next steps (written 14 Dec 2026)

## Where things stand
- **Live app + `Data-bundles.ipynb`** = the project so far (October data, 16 bundles). They match each other and work. They'll be improved in place as the new analysis comes together.
- **New direction** = in `project_template.md`: new problem statement (Q1), questions and example users (Q3), benefits (Q4), plus working notes and angles at the bottom.
- **New data** = `Data/bundles/bundles_raw.csv`: 57 bundles (37 Safaricom, 20 Airtel) collected from USSD on 14 Dec 2026.

## Decision (updated 17 Dec 2026)
**One project, one repo, one app.** No separate version-2 folder.
- Keep this repo and the live app; improve them in place.
- At most, add a **new notebook** for the new analysis. The old notebook stays as a record of where I started.
- Update the app, README and other files as the new analysis comes together.

## Steps, one at a time
1. Copy tonight's screenshots from my phone into `Data/bundles/screenshots/` (evidence for the data).
2. Check two unclear bundles:
   - Safaricom KES 50 = 400 MB + free YouTube: how long does it last?
   - Airtel KES 50 = 500 MB + WhatsApp (in the 7-day menu): is it really 7 days?
3. Collect router / MiFi plan prices from the Safaricom and Airtel websites (public prices).
4. Fill in Q2 (tools) in `project_template.md`.
5. Start the new notebook: load and clean `bundles_raw.csv` (add GB, KES per GB, validity in days), then take a first look.
6. Then plan the "pick your situation" logic: duration + what you use data for → best bundle(s).

## The project must meet the capstone brief (checked 17 Dec 2026)

**Already done:** not Kaggle, a real join (towers to counties), an engineered column (price per GB), charts + live Streamlit app, clear problem statement, bias section.

**Gaps to cover:**
1. **uv project:** `pyproject.toml` + `uv.lock` committed (not just `requirements.txt`).
2. **≥10,000 rows after joining:** the current joined tower data is about 5,856 rows.
3. **Phase 1, Business Understanding:** one-sentence question, the decision it supports, and a **hypothesis written before the analysis**.
4. **Phase 2, Data Understanding:** per source: shape, dtypes, missing values (`.info()`, `.describe()`), central tendency + spread, and at least one **distribution plot** described (skewed? normal?).
5. **Phase 3, Data Preparation:** reason for every cleaning decision; join with **before/after row counts**; at least one engineered column.
6. **Phase 4, Modeling:** one **probability or correlation** quantity, using columns from more than one source, tied to the question.
7. **Phase 5, Evaluation:** **3 hypothesis tests** (2 core: z-test, t-test, ANOVA or chi-square; plus 1 A/B-style group comparison). For each: H0/H1, real statistic + p-value, reject or not at 0.05, what the p-value does **not** mean, and no causation claims on the A/B one.
8. **Phase 6, Deployment:** clear, labelled charts for a non-technical viewer, in the live app.
9. **Slides:** one slide per CRISP-DM phase.
10. **Article:** published on **Medium or Substack**, for a general reader.
11. **README:** the question + links to all four deliverables (repo, app, slides, article).

## Teacher feedback (to carry forward)
- **Big theme:** practise data storytelling; keep doing real-world projects.
- **Explain each chart:** say *why* that chart type was chosen (e.g. "a scatter plot shows the relationship between two variables").
- **Pre-attentive attributes:** use colour or emphasis so the key result stands out.
- **Filters:** keep the interactivity (praised), add filters where they help analysis.
- **What worked:** a relatable problem statement, and charts tied clearly to it.
- **Peer notes (Melody, Kai):** state clearly which factors are compared; consider more factors (coverage, speed, reliability, what users prioritise); give background on the networks (maybe Telkom); show the users the facts and let them pick.
