1. What is the problem you are solving?
> Businesses or your audience care about problems. Make the problem clear and relatable

Mobile data is a daily expense for most Kenyans. Safaricom and Airtel both advertise bigger bundles for the same price, so it's hard to tell which one actually gives better value. This project compares their daily, weekly and monthly bundles by **price per GB** and **4G coverage**, so people can pick the network that suits them.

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

- **Airtel is cheaper per GB in every tier**, and gives 9–60% more data at the same price.
- For a heavy user (~59 GB/month), Airtel saves about **KES 500–1,000 a month**.
- **Aha moment:** cheaper isn't automatically better. Safaricom has 4G towers in 34 of 47 counties; Airtel in 25. If Airtel's signal is weak where you live, Safaricom's higher price buys you coverage.
- **What I compared:** price and 4G coverage. **What I didn't:** speed, reliability and customer experience. Those would be the next factors to add.

4. How would a business or a community (for Social Impact Projects) benefit from your work?
> Be specific. Think money saved, process improves, better decisions made
> That’s your **real value**

- **Money saved:** a remote worker or student can save up to KES 1,000 a month by choosing the right network and bundle.
- **Better decisions:** the app lets each person enter their own data need and see the cheapest option, instead of trusting adverts.
- **Fair choice:** the goal isn't to crown a winner, but to show the facts so people can choose what fits where they live.
