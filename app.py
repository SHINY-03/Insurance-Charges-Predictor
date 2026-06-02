"""
app.py — Page 1: Home
Insurance Charges Predictor — Final Year Major Project
"""

import streamlit as st

st.set_page_config(
    page_title="Insurance Predictor",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="expanded",
)

from theme import inject_theme
inject_theme()

import model_handler as mh

# Load and cache model globally
model = mh.load_insurance_model()
st.session_state["model"] = model

# ── Hero ──────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
    <h1>🩺 Insurance Charges Predictor</h1>
    <p>AI-powered premium estimation · SHAP Explainability · What-If Simulator · PDF Reports</p>
</div>
""", unsafe_allow_html=True)

# ── Feature boxes ─────────────────────────────────────────────────────────────
st.markdown("### What this app does")
c1, c2, c3, c4 = st.columns(4)

features = [
    ("🤖", "AI Prediction", "Gradient Boosting model estimates your insurance charges instantly."),
    ("🧠", "SHAP Explainability", "Understand exactly which factors drive your predicted premium."),
    ("🔀", "What-If Simulator", "Explore how changing inputs affects your predicted charge."),
    ("📄", "PDF Report", "Download a full summary of your prediction and recommendations."),
]

for col, (icon, title, desc) in zip([c1, c2, c3, c4], features):
    with col:
        st.markdown(f"""
        <div class="feature-box">
            <div class="feature-icon">{icon}</div>
            <h3>{title}</h3>
            <p>{desc}</p>
        </div>
        """, unsafe_allow_html=True)

# ── How to use ────────────────────────────────────────────────────────────────
st.markdown("<br>", unsafe_allow_html=True)
st.markdown("### How to use")

s1, s2, s3, s4 = st.columns(4)
steps = [
    ("1", "Go to **📝 Inputs** page and fill in your details."),
    ("2", "Head to **🚀 Predict** page and click Predict."),
    ("3", "Explore **🔬 Features** page for SHAP, What-If & PDF."),
    ("4", "Download your **PDF Report** for records."),
]
for col, (num, text) in zip([s1, s2, s3, s4], steps):
    with col:
        st.markdown(f"""
        <div class="info-card">
            <p><span class="step-badge">{num}</span> {text}</p>
        </div>
        """, unsafe_allow_html=True)

# ── Model info ────────────────────────────────────────────────────────────────
st.markdown("<br>", unsafe_allow_html=True)
with st.expander("ℹ️ About the Model"):
    mc1, mc2 = st.columns(2)
    with mc1:
        st.markdown("""
        **Model:** Gradient Boosting Regressor  
        **Library:** scikit-learn  
        **Task:** Insurance charge regression  
        """)
    with mc2:
        st.markdown("""
        **Features used:**
        - Number of Children
        - Claim Amount
        - Past Consultations
        - Hospital Expenditure
        - Annual Salary
        """)

st.markdown("<br>", unsafe_allow_html=True)
st.markdown(
    "<p style='text-align:center; color:#4b6cb7; font-size:0.8rem;'>"
    "Final Year Major Project · Insurance Charges Predictor · Built with Streamlit</p>",
    unsafe_allow_html=True
)

# ── Navigation button ─────────────────────────────────────────────────────────
st.markdown("<br>", unsafe_allow_html=True)
col_nav = st.columns([3,1,3])
with col_nav[1]:
    if st.button("📝 Go to Inputs →", use_container_width=True):
        st.switch_page("pages/1_📝_Inputs.py")
