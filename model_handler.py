"""
model_handler.py
----------------
Insurance Charges Predictor — Final Year Major Project
Handles: model loading, prediction, SHAP explainability, What-If simulation.

NOTE: The trained model (GradientBoostingRegressor) uses exactly these 5 features:
      children, Claim_Amount, past_consultations, Hospital_expenditure, Anual_Salary
"""

import pickle
import numpy as np
import pandas as pd
import streamlit as st

# ── Feature metadata ──────────────────────────────────────────────────────────

FEATURE_NAMES = [
    "children",
    "Claim_Amount",
    "past_consultations",
    "Hospital_expenditure",
    "Anual_Salary",
]

FEATURE_LABELS = {
    "children":             "No. of Children",
    "Claim_Amount":         "Claim Amount (₹)",
    "past_consultations":   "Past Consultations",
    "Hospital_expenditure": "Hospital Expenditure (₹)",
    "Anual_Salary":         "Annual Salary (₹)",
}

FEATURE_DEFAULTS = {
    "children":             2,
    "Claim_Amount":         10_000,
    "past_consultations":   5,
    "Hospital_expenditure": 20_000,
    "Anual_Salary":         500_000,
}

FEATURE_RANGES = {
    "children":             (0, 10),
    "Claim_Amount":         (0, 500_000),
    "past_consultations":   (0, 50),
    "Hospital_expenditure": (0, 300_000),
    "Anual_Salary":         (50_000, 5_000_000),
}

MODEL_PATH = "Insurance_Model.pkl"


# ── Model Loading ─────────────────────────────────────────────────────────────

@st.cache_resource(show_spinner="Loading prediction model…")
def load_insurance_model(model_path: str = MODEL_PATH):
    """Load and cache the trained GradientBoostingRegressor from disk."""
    try:
        with open(model_path, "rb") as f:
            model = pickle.load(f)
        return model
    except FileNotFoundError:
        st.error(
            f"❌ Model file **{model_path}** not found. "
            "Please place it in the same folder as app.py."
        )
        st.stop()
    except Exception as e:
        st.error(f"❌ Failed to load model: {e}")
        st.stop()


# ── Prediction ────────────────────────────────────────────────────────────────

def build_input_df(user_inputs: dict) -> pd.DataFrame:
    """Convert user_inputs dict → correctly-ordered single-row DataFrame."""
    row = {feat: user_inputs[feat] for feat in FEATURE_NAMES}
    return pd.DataFrame([row])


def get_prediction(model, user_inputs: dict) -> dict:
    """
    Run the model on user_inputs and return a structured results dict.

    Returns:
        predicted_charge  (float)
        risk_tier         (str)
        risk_color        (str hex)
        input_df          (pd.DataFrame)
        recommendations   (list[str])
    """
    try:
        input_df  = build_input_df(user_inputs)
        predicted = float(model.predict(input_df)[0])
        predicted = max(0.0, predicted)

        if predicted < 5_000:
            tier, color = "Low Risk",    "#3dd68c"
        elif predicted <= 20_000:
            tier, color = "Medium Risk", "#f5c542"
        else:
            tier, color = "High Risk",   "#ff5f6d"

        return {
            "predicted_charge": predicted,
            "risk_tier":        tier,
            "risk_color":       color,
            "input_df":         input_df,
            "recommendations":  _generate_recommendations(user_inputs, predicted),
        }
    except Exception as e:
        st.error(f"❌ Prediction error: {e}")
        return None


def _generate_recommendations(inputs: dict, charge: float) -> list:
    recs = []
    if inputs["Claim_Amount"] > 100_000:
        recs.append("📋 High claim amount — consider reviewing your policy coverage limits.")
    if inputs["past_consultations"] > 15:
        recs.append("🏥 Frequent past consultations — a preventive care plan may cut future costs.")
    if inputs["Hospital_expenditure"] > 80_000:
        recs.append("💊 High hospital expenditure — explore cashless network hospitals.")
    if inputs["children"] >= 3:
        recs.append("👨‍👩‍👧‍👦 Family floater plans are more cost-effective for larger families.")
    if charge > 20_000:
        recs.append("🛡️ Consider a top-up or super top-up policy to cover high predicted charges.")
    if not recs:
        recs.append("✅ Great profile! Maintain your current lifestyle for continued low premiums.")
    return recs


# ── SHAP Explainability ───────────────────────────────────────────────────────

def get_shap_values(model, input_df: pd.DataFrame):
    """
    Returns (shap_vals array, feature_names list) for a single prediction row.
    Requires:  pip install shap
    Falls back to None gracefully when shap is not installed.
    """
    try:
        import shap
        explainer   = shap.TreeExplainer(model)
        shap_values = explainer.shap_values(input_df)
        return shap_values[0], FEATURE_NAMES
    except ImportError:
        return None, None
    except Exception as e:
        st.warning(f"SHAP unavailable: {e}")
        return None, None


def get_feature_importances(model) -> pd.DataFrame:
    """Built-in feature importance — used as fallback when SHAP is absent."""
    return pd.DataFrame({
        "feature":    FEATURE_NAMES,
        "label":      [FEATURE_LABELS[f] for f in FEATURE_NAMES],
        "importance": model.feature_importances_,
    }).sort_values("importance", ascending=True).reset_index(drop=True)


# ── What-If Simulation ────────────────────────────────────────────────────────

def simulate_scenarios(model, base_inputs: dict) -> pd.DataFrame:
    """
    Vary each feature at -40%, -20%, 0%, +20%, +40% of the user's value
    while holding others constant.  Returns tidy DataFrame for charting.
    """
    rows = []
    for feat in FEATURE_NAMES:
        base_val = base_inputs[feat]
        for pct in [-40, -20, 0, 20, 40]:
            modified       = dict(base_inputs)
            modified[feat] = max(0, base_val * (1 + pct / 100))
            pred           = float(model.predict(build_input_df(modified))[0])
            rows.append({
                "Feature":    FEATURE_LABELS[feat],
                "Change (%)": pct,
                "Prediction": max(0.0, pred),
            })
    return pd.DataFrame(rows)
