
from models.bill_predictor import calculate_tiered_bill

def generate_recommendations(user_row, predicted_kwh, current_bill):
    recs = []
    
    if user_row["ac_hours"] > 5:
        saved_kwh = (user_row["ac_hours"] - 5) * 45
        new_bill = calculate_tiered_bill(predicted_kwh - saved_kwh, user_row["peak_hour_ratio"])
        recs.append({
            "Action": f"Reduce daily AC usage from {user_row['ac_hours']:.1f} hrs to 5.0 hrs (or raise thermostat by 2°C)",
            "kWh_Saved": round(saved_kwh, 1),
            "Estimated_Savings_INR": round(current_bill - new_bill, 2)
        })

    if user_row["peak_hour_ratio"] > 0.35:
        new_bill = calculate_tiered_bill(predicted_kwh, 0.20)
        recs.append({
            "Action": "Shift washing machine & water heater loads from peak hours (6 PM–10 PM) to off-peak hours",
            "kWh_Saved": 0.0,
            "Estimated_Savings_INR": round(current_bill - new_bill, 2)
        })

    if user_row["heater_hours"] > 1.5:
        saved_kwh = (user_row["heater_hours"] - 1.5) * 60
        new_bill = calculate_tiered_bill(predicted_kwh - saved_kwh, user_row["peak_hour_ratio"])
        recs.append({
            "Action": f"Cut water heater runtime from {user_row['heater_hours']:.1f} hrs to 1.5 hrs/day",
            "kWh_Saved": round(saved_kwh, 1),
            "Estimated_Savings_INR": round(current_bill - new_bill, 2)
        })

    return recs
