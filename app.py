
import streamlit as st
import pandas as pd
from models.bill_predictor import train_predictor, calculate_tiered_bill
from explainability.shap_explainer import explain_prediction
from optimizer.energy_optimizer import generate_recommendations

st.set_page_config(page_title="Explainable AI Smart Energy Optimizer", layout="wide")
st.title("⚡ Explainable AI Framework for Smart Electricity Bill Prediction")

model, _ = train_predictor()

st.sidebar.header("Household Usage Inputs")
ac_hours = st.sidebar.slider("Daily AC Usage (Hours)", 0.0, 12.0, 7.5)
heater_hours = st.sidebar.slider("Daily Water Heater Usage (Hours)", 0.0, 4.0, 2.0)
wm_cycles = st.sidebar.slider("Monthly Washing Machine Cycles", 0, 15, 8)
fridge_kwh = st.sidebar.slider("Monthly Refrigerator Consumption (kWh)", 35.0, 65.0, 48.0)
peak_ratio = st.sidebar.slider("Peak-Hour Usage Ratio (6 PM – 10 PM)", 0.1, 0.8, 0.45)
avg_temp = st.sidebar.slider("Average Outdoor Temperature (°C)", 22.0, 40.0, 32.0)

user_df = pd.DataFrame([{
    "ac_hours": ac_hours,
    "heater_hours": heater_hours,
    "washing_machine_cycles": wm_cycles,
    "fridge_kwh": fridge_kwh,
    "peak_hour_ratio": peak_ratio,
    "avg_temp_c": avg_temp
}])

pred_kwh = float(model.predict(user_df)[0])
pred_bill = calculate_tiered_bill(pred_kwh, peak_ratio)

col1, col2 = st.columns(2)
col1.metric("Predicted Monthly Consumption", f"{pred_kwh:.1f} kWh")
col2.metric("Estimated Monthly Bill", f"₹ {pred_bill:.2f}")

st.subheader("🔍 SHAP Feature Attribution (Why Your Bill Is High)")
contributions, _ = explain_prediction(model, user_df)
st.bar_chart(contributions.set_index("Feature")["SHAP_Impact_kWh"])

st.subheader("💡 Personalized Energy Optimization Plan")
recs = generate_recommendations(user_df.iloc[0], pred_kwh, pred_bill)
if recs:
    st.table(pd.DataFrame(recs))
else:
    st.success("Your consumption is already well-optimized!")
