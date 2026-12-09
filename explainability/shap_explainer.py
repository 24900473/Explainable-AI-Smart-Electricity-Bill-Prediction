
import shap
import pandas as pd

def explain_prediction(model, user_input_df):
    explainer = shap.TreeExplainer(model)
    shap_values = explainer.shap_values(user_input_df)
    
    contributions = pd.DataFrame({
        "Feature": user_input_df.columns,
        "Input_Value": user_input_df.iloc[0].values,
        "SHAP_Impact_kWh": shap_values[0]
    }).sort_values(by="SHAP_Impact_kWh", ascending=False)
    
    return contributions, explainer.expected_value
