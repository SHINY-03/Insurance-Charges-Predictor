"""
recommendation.py
-----------------
Insurance Charges Predictor — Final Year Major Project
Handles: risk categorisation, plan recommendations, personalised suggestions,
         premium explanation, and provider links.
"""


def get_risk_category(prediction: float) -> tuple:
    """
    Categorise risk based on predicted insurance charge.

    Returns:
        (risk_label str, streamlit_status str)
    """
    if prediction < 5_000:
        return "Low Risk",    "info"
    elif prediction <= 20_000:
        return "Medium Risk", "warning"
    else:
        return "High Risk",   "error"


def get_plan_recommendation(risk_category: str) -> str:
    plans = {
        "Low Risk":    "Basic Health Plan — Essential coverage at the lowest premiums.",
        "Medium Risk": "Family Floater Plan — Balanced coverage for the entire family.",
        "High Risk":   "Comprehensive Plan with Critical Illness Add-ons — Maximum protection & specialised care.",
    }
    return plans.get(risk_category, "Basic Health Plan — Essential coverage at the lowest premiums.")


def get_personalized_suggestions(age: int, smoker: str, health_score: int) -> list:
    suggestions = []
    if age >= 50:
        suggestions.append(
            "👴 **Senior Profile:** At age 50+, we recommend a **Comprehensive Plan** with "
            "critical illness and domiciliary care benefits."
        )
    elif age >= 35:
        suggestions.append(
            "🧑 **Mid-Age Profile:** Consider adding **Top-Up Coverage** to your base plan "
            "as health risks gradually increase after 35."
        )
    if smoker == "Yes":
        suggestions.append(
            "🚬 **Smoker Status:** Being a smoker increases health risks significantly. "
            "We recommend a **Higher Coverage Plan** with respiratory care benefits."
        )
    if health_score < 5:
        suggestions.append(
            "🏥 **Health Score:** Consider **Wellness-based Plans** that offer discounts "
            "for achieving health milestones (e.g., step targets, annual check-ups)."
        )
    return suggestions


def get_explanation(smoker: str, age: int, hospital_exp: float, prediction: float) -> str:
    reasons = []
    if smoker == "Yes":
        reasons.append("smoker status (higher actuarial risk)")
    if age >= 50:
        reasons.append("age above 50 (higher likelihood of medical claims)")
    if hospital_exp > 80_000:
        reasons.append("significant historical hospital expenditure")
    if not reasons:
        if prediction > 15_000:
            return ("The premium is moderate/high primarily due to general demographic "
                    "factors and market rates for your profile.")
        return "The premium is low — your profile indicates healthy financial and medical patterns."
    return f"The predicted premium is influenced by your {', '.join(reasons)}."


def get_provider_links() -> list:
    return [
        {"name": "LIC India",      "url": "https://www.licindia.in/"},
        {"name": "HDFC ERGO",      "url": "https://www.hdfcergo.com/"},
        {"name": "ICICI Lombard",  "url": "https://www.icicilombard.com/"},
        {"name": "Star Health",    "url": "https://www.starhealth.in/"},
    ]
