# Next steps (written 14 Dec 2026)

## Where things stand
- **Live app + `Data-bundles.ipynb`** = version 1 of the project (October data, 16 bundles). They match each other and work. Leave them as they are for now.
- **New direction** = in `project_template.md`: new problem statement (Q1), questions and example users (Q3), benefits (Q4), plus working notes and angles at the bottom.
- **New data** = `Data/bundles/bundles_raw.csv`: 57 bundles (37 Safaricom, 20 Airtel) collected from USSD on 14 Dec 2026.

## Decision
Don't edit the old notebook. Start a **new notebook** for version 2, so the working project stays safe until the new one is ready.

## Steps, one at a time
1. Copy tonight's screenshots from my phone into `Data/bundles/screenshots/` (evidence for the data).
2. Check two unclear bundles:
   - Safaricom KES 50 = 400 MB + free YouTube: how long does it last?
   - Airtel KES 50 = 500 MB + WhatsApp (in the 7-day menu): is it really 7 days?
3. Collect router / MiFi plan prices from the Safaricom and Airtel websites (public prices).
4. Fill in Q2 (tools) in `project_template.md`.
5. Start the new notebook: load and clean `bundles_raw.csv` (add GB, KES per GB, validity in days), then take a first look.
6. Then plan the "pick your situation" logic: duration + what you use data for → best bundle(s).
