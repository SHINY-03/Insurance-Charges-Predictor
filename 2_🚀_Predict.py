"""
pages/2_🚀_Predict.py — Page 3: Prediction & Recommendations
"""

import streamlit as st

st.set_page_config(
    page_title="Predict — Insurance Predictor",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded",
)

import sys
sys.path.append(".")
from theme import inject_theme
import model_handler as mh
import recommendation as rec

inject_theme()

# ── Header ────────────────────────────────────────────────────────────────────
st.markdown("""
<div style="background:linear-gradient(135deg,#1a3a6b,#1a56db);
            border-radius:16px; padding:2rem 2.5rem; margin-bottom:1.5rem;">
    <h1 style="color:#fff;margin:0;font-family:Syne,sans-serif;">🚀 Predict Your Premium</h1>
    <p style="color:#cfe0ff;margin:0.3rem 0 0;">
        Run the AI model and get your personalised insurance charge estimate.
    </p>
</div>
""", unsafe_allow_html=True)

# ── Guard: check inputs saved ─────────────────────────────────────────────────
if not st.session_state.get("inputs_saved"):
    st.warning("⚠️ Please fill in your details on the **📝 Inputs** page first.")
    st.stop()

# ── Show input summary ────────────────────────────────────────────────────────
with st.expander("📋 Your saved inputs", expanded=False):
    sc1, sc2, sc3 = st.columns(3)
    saved = [
        ("Gender",               st.session_state.get("gender")),
        ("Smoker",               st.session_state.get("smoker")),
        ("Age",                  st.session_state.get("age")),
        ("Children",             st.session_state.get("children")),
        ("Claim Amount",         f"₹{st.session_state.get('Claim_Amount',0):,.0f}"),
        ("Past Consultations",   st.session_state.get("past_consultations")),
        ("Hospital Expenditure", f"₹{st.session_state.get('Hospital_expenditure',0):,.0f}"),
        ("Annual Salary",        f"₹{st.session_state.get('Anual_Salary',0):,.0f}"),
        ("Health Score",         f"{st.session_state.get('health_score')} / 10"),
    ]
    for i, (label, val) in enumerate(saved):
        col = [sc1, sc2, sc3][i % 3]
        with col:
            st.markdown(f"""
            <div class="metric-card" style="margin-bottom:0.6rem;">
                <div class="metric-label">{label}</div>
                <div class="metric-value" style="font-size:1.1rem;">{val}</div>
            </div>""", unsafe_allow_html=True)

# ── Predict button ────────────────────────────────────────────────────────────
st.markdown("<br>", unsafe_allow_html=True)
if st.button("🚀 Run Prediction", use_container_width=True, type="primary"):
    model = st.session_state.get("model")
    if not model:
        import model_handler as mh2
        model = mh2.load_insurance_model()
        st.session_state["model"] = model

    user_inputs = {
        "children":             st.session_state["children"],
        "Claim_Amount":         st.session_state["Claim_Amount"],
        "past_consultations":   st.session_state["past_consultations"],
        "Hospital_expenditure": st.session_state["Hospital_expenditure"],
        "Anual_Salary":         st.session_state["Anual_Salary"],
        "gender":               st.session_state["gender"],
        "smoker":               st.session_state["smoker"],
        "age":                  st.session_state["age"],
        "health_score":         st.session_state["health_score"],
    }

    result = mh.get_prediction(model, user_inputs)
    if result:
        st.session_state["result"]      = result
        st.session_state["user_inputs"] = user_inputs

# ── Results ───────────────────────────────────────────────────────────────────
if st.session_state.get("result"):
    result      = st.session_state["result"]
    user_inputs = st.session_state["user_inputs"]
    charge      = result["predicted_charge"]
    tier        = result["risk_tier"]
    color       = result["risk_color"]
    annual      = user_inputs["Anual_Salary"]
    pct         = (charge / annual * 100) if annual > 0 else 0

    st.markdown("---")

    # ── Metric cards ──────────────────────────────────────────────────────────
    m1, m2, m3 = st.columns(3)
    with m1:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">💰 Estimated Annual Charge</div>
            <div class="metric-value">₹{charge:,.0f}</div>
        </div>""", unsafe_allow_html=True)
    with m2:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">⚠️ Risk Category</div>
            <div class="metric-value" style="color:{color};">{tier}</div>
        </div>""", unsafe_allow_html=True)
    with m3:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">📊 % of Annual Salary</div>
            <div class="metric-value">{pct:.1f}%</div>
        </div>""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Two-column results ────────────────────────────────────────────────────
    col1, col2 = st.columns(2)

    with col1:
        st.markdown('<div class="section-title">💡 Why This Premium?</div>', unsafe_allow_html=True)
        explanation = rec.get_explanation(
            user_inputs["smoker"], user_inputs["age"],
            user_inputs["Hospital_expenditure"], charge,
        )
        st.info(explanation)

        st.markdown('<div class="section-title">🛡️ Recommended Plan</div>', unsafe_allow_html=True)
        plan = rec.get_plan_recommendation(tier)
        st.success(f"**{plan}**")

    with col2:
        st.markdown('<div class="section-title">📌 Key Insights</div>', unsafe_allow_html=True)
        for r in result["recommendations"]:
            st.markdown(f'<div class="rec-card">{r}</div>', unsafe_allow_html=True)

        st.markdown('<div class="section-title">🌱 Personalised Advice</div>', unsafe_allow_html=True)
        suggestions = rec.get_personalized_suggestions(
            user_inputs["age"], user_inputs["smoker"], user_inputs["health_score"]
        )
        if suggestions:
            for s in suggestions:
                st.markdown(f'<div class="rec-card">{s}</div>', unsafe_allow_html=True)
        else:
            st.markdown('<div class="rec-card">✅ Your profile looks great! Keep it up.</div>',
                        unsafe_allow_html=True)

    # ── Provider links ────────────────────────────────────────────────────────
    st.markdown("---")
    st.markdown('<div class="section-title">🔗 Top Insurance Providers</div>', unsafe_allow_html=True)
    providers = rec.get_provider_links()
    pcols = st.columns(len(providers))
    for col, p in zip(pcols, providers):
        with col:
            st.link_button(p["name"], p["url"], use_container_width=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.info("📊 For SHAP Explainability, What-If Simulator & PDF Report → go to the **🔬 Features** page!")

# ── Navigation ────────────────────────────────────────────────────────────────
st.markdown("<br>", unsafe_allow_html=True)
col_nav = st.columns([3,1,3])
with col_nav[1]:
    if st.button("🔬 Go to Features →", use_container_width=True):
        st.switch_page("pages/3_🔬_Features.py")
