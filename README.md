# An Explainable AI Framework for Smart Electricity Bill Prediction and Personalized Energy Optimization

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![XGBoost](https://img.shields.io/badge/Model-XGBoost-green)
![SHAP](https://img.shields.io/badge/XAI-SHAP-orange)
![Streamlit](https://img.shields.io/badge/Dashboard-Streamlit-red)

## Abstract
Traditional smart meter dashboards display raw electricity consumption without explaining *why* a monthly bill spiked or *how* a household can reduce costs. This project presents an end-to-end **Explainable AI (XAI)** framework that predicts monthly electricity consumption (kWh) and tiered electricity bills using **XGBoost**, attributes exact kWh contributions to individual appliances and peak-hour usage via **SHAP (SHapley Additive exPlanations)**, and generates personalized, tariff-aware energy optimization recommendations.

---

## System Architecture
1. **Forecasting & Tariff Engine (`models/bill_predictor.py`):** Trains an XGBoost Regressor on household appliance runtimes, peak-hour ratios, and ambient temperature, mapping predicted kWh to progressive slab tariffs and peak-hour surcharges.
2. **Explainable AI Attribution (`explainability/shap_explainer.py`):** Uses `shap.TreeExplainer` to compute local feature attributions, quantifying how much each appliance or usage habit increases or decreases the baseline bill.
3. **Personalized Energy Optimizer (`optimizer/energy_optimizer.py`):** Analyzes high-impact SHAP drivers to simulate load-shifting (peak to off-peak) and runtime reductions, outputting actionable steps with exact INR savings.
4. **Interactive Web Dashboard (`app.py`):** A real-time Streamlit interface allowing users to adjust household usage parameters, inspect SHAP feature attribution charts, and view personalized savings plans.

---

## Project Structure
```text
Explainable-AI-Smart-Electricity-Bill-Prediction/
├── models/
│   ├── __init__.py
│   └── bill_predictor.py       # XGBoost regression model & tiered tariff calculator
├── explainability/
│   ├── __init__.py
│   └── shap_explainer.py       # SHAP TreeExplainer attribution module
├── optimizer/
│   ├── __init__.py
│   └── energy_optimizer.py     # Personalized load-shifting & savings engine
├── app.py                      # Streamlit interactive web application
├── requirements.txt            # Project dependencies
├── .gitignore                  # Python cache & environment ignores
└── README.md                   # Project documentation

```
## Tariff Structure
* **0 – 100 kWh:** ₹0.00 / kWh (Base Subsidized Slab)
* **101 – 200 kWh:** ₹2.25 / kWh
* **201 – 400 kWh:** ₹4.50 / kWh
* **401 – 500 kWh:** ₹6.00 / kWh
* **Above 500 kWh:** ₹8.00 / kWh
* **Peak-Hour Surcharge:** +15% applied proportionally to usage between **6:00 PM – 10:00 PM**.


## Live Demo & Screenshots
* **Live Web App:** https://explainable-ai-smart-electricity-bill-prediction-algmvkelnh77a.streamlit.app/

<img width="1912" height="1012" alt="Screenshot 2026-12-09 103536" src="https://github.com/user-attachments/assets/a523fc37-e418-4404-af7f-b67532d094a5" />
<img width="1912" height="1031" alt="Screenshot 2026-12-09 103550" src="https://github.com/user-attachments/assets/b4c46a3c-68a4-4781-860c-10000a19a369" />



## Model Performance
| Metric | Score | Description |
| :--- | :---: | :--- |
| **$R^2$ Score** | `0.98+` | Variance in monthly kWh explained by appliance & weather features |
| **RMSE** | `~11.5 kWh` | Root Mean Squared Error on unseen test households |
| **MAE** | `~9.1 kWh` | Average monthly unit prediction error |




