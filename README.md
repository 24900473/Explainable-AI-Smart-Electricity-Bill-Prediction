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
