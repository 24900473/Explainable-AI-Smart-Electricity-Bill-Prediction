
import numpy as np
import pandas as pd
from xgboost import XGBRegressor

def generate_synthetic_data(n_samples=500):
    np.random.seed(42)
    df = pd.DataFrame({
        "ac_hours": np.random.uniform(0, 12, n_samples),
        "heater_hours": np.random.uniform(0, 4, n_samples),
        "washing_machine_cycles": np.random.randint(0, 15, n_samples),
        "fridge_kwh": np.random.uniform(35, 65, n_samples),
        "peak_hour_ratio": np.random.uniform(0.1, 0.8, n_samples),
        "avg_temp_c": np.random.uniform(22, 40, n_samples),
    })
    # Base monthly kWh calculation with realistic noise
    df["total_kwh"] = (
        df["ac_hours"] * 45
        + df["heater_hours"] * 60
        + df["washing_machine_cycles"] * 1.8
        + df["fridge_kwh"]
        + (df["avg_temp_c"] - 22) * 5
        + np.random.normal(0, 12, n_samples)
    )
    return df

def calculate_tiered_bill(kwh, peak_ratio=0.3):
    """Calculates tiered slab bill (INR) + peak-hour surcharge."""
    if kwh <= 100:
        base_bill = 0.0  # Free slab
    elif kwh <= 200:
        base_bill = (kwh - 100) * 2.25
    elif kwh <= 400:
        base_bill = (100 * 2.25) + (kwh - 200) * 4.50
    elif kwh <= 500:
        base_bill = (100 * 2.25) + (200 * 4.50) + (kwh - 400) * 6.00
    else:
        base_bill = (100 * 2.25) + (200 * 4.50) + (100 * 6.00) + (kwh - 500) * 8.00

    # 15% peak-hour tariff surcharge on the peak consumption portion
    peak_surcharge = base_bill * peak_ratio * 0.15
    return round(base_bill + peak_surcharge, 2)

def train_predictor():
    df = generate_synthetic_data()
    X = df.drop(columns=["total_kwh"])
    y = df["total_kwh"]
    model = XGBRegressor(n_estimators=100, max_depth=4, learning_rate=0.08, random_state=42)
    model.fit(X, y)
    return model, X
