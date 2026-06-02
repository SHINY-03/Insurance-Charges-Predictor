"""
pages/1_📝_Inputs.py — Page 2: Input Parameters
"""

import streamlit as st

st.set_page_config(
    page_title="Inputs — Insurance Predictor",
    page_icon="📝",
    layout="wide",
    initial_sidebar_state="expanded",
)

import sys
sys.path.append(".")
from theme import inject_theme
from model_handler import FEATURE_RANGES, FEATURE_DEFAULTS

inject_theme()

# ── Header ────────────────────────────────────────────────────────────────────
st.markdown("""
<div style="background:linear-gradient(135deg,#1a3a6b,#1a56db);
            border-radius:16px; padding:2rem 2.5rem; margin-bottom:1.5rem;">
    <h1 style="color:#fff;margin:0;font-family:Syne,sans-serif;">📝 Enter Your Details</h1>
    <p style="color:#cfe0ff;margin:0.3rem 0 0;">Fill in all fields, then go to the Predict page.</p>
</div>
""", unsafe_allow_html=True)

# ── Form ──────────────────────────────────────────────────────────────────────
with st.form("input_form"):
    st.markdown('<div class="section-title">👤 Personal Information</div>', unsafe_allow_html=True)
    col1, col2, col3 = st.columns(3)

    with col1:
        gender = st.selectbox("Gender", ["Male", "Female"],
            index=0 if st.session_state.get("gender","Male")=="Male" else 1)
    with col2:
        smoker = st.selectbox("Smoker?", ["No", "Yes"],
            index=0 if st.session_state.get("smoker","No")=="No" else 1)
    with col3:
        age = st.number_input("Age", min_value=18, max_value=100,
            value=st.session_state.get("age", 30), step=1)

    st.markdown('<div class="section-title">📊 Medical & Financial Details</div>', unsafe_allow_html=True)
    col4, col5 = st.columns(2)

    with col4:
        children = st.number_input(
            "Number of Children",
            min_value=FEATURE_RANGES["children"][0],
            max_value=FEATURE_RANGES["children"][1],
            value=st.session_state.get("children", FEATURE_DEFAULTS["children"]),
            step=1,
            help="Total number of dependants covered under the policy."
        )
        claim_amount = st.number_input(
            "Claim Amount (₹)",
            min_value=float(FEATURE_RANGES["Claim_Amount"][0]),
            max_value=float(FEATURE_RANGES["Claim_Amount"][1]),
            value=float(st.session_state.get("Claim_Amount", FEATURE_DEFAULTS["Claim_Amount"])),
            step=1000.0,
            help="Total insurance claim amount raised previously."
        )
        past_consultations = st.number_input(
            "Past Consultations",
            min_value=FEATURE_RANGES["past_consultations"][0],
            max_value=FEATURE_RANGES["past_consultations"][1],
            value=st.session_state.get("past_consultations", FEATURE_DEFAULTS["past_consultations"]),
            step=1,
            help="Number of doctor/hospital consultations in the past year."
        )

    with col5:
        hospital_exp = st.number_input(
            "Hospital Expenditure (₹)",
            min_value=float(FEATURE_RANGES["Hospital_expenditure"][0]),
            max_value=float(FEATURE_RANGES["Hospital_expenditure"][1]),
            value=float(st.session_state.get("Hospital_expenditure", FEATURE_DEFAULTS["Hospital_expenditure"])),
            step=1000.0,
            help="Total money spent on hospital bills."
        )
        annual_salary = st.number_input(
            "Annual Salary (₹)",
            min_value=float(FEATURE_RANGES["Anual_Salary"][0]),
            max_value=float(FEATURE_RANGES["Anual_Salary"][1]),
            value=float(st.session_state.get("Anual_Salary", FEATURE_DEFAULTS["Anual_Salary"])),
            step=10_000.0,
            help="Your total annual income before tax."
        )
        health_score = st.slider(
            "Personal Health Score (1–10)", 1, 10,
            value=st.session_state.get("health_score", 7),
            help="Self-rated health: 1 = very poor, 10 = excellent."
        )

    st.markdown("<br>", unsafe_allow_html=True)
    submitted = st.form_submit_button("💾 Save & Continue to Predict →", use_container_width=True)

if submitted:
    # Save everything to session state
    st.session_state.update({
        "gender":             gender,
        "smoker":             smoker,
        "age":                age,
        "children":           children,
        "Claim_Amount":       claim_amount,
        "past_consultations": past_consultations,
        "Hospital_expenditure": hospital_exp,
        "Anual_Salary":       annual_salary,
        "health_score":       health_score,
        "inputs_saved":       True,
    })
    st.markdown("""
    <div style="
        background: linear-gradient(135deg, #eef4ff, #dceeff);
        border: 2px solid #1a56db;
        border-radius: 16px;
        padding: 1.6rem 2rem;
        text-align: center;
        animation: popIn 0.5s cubic-bezier(0.175, 0.885, 0.32, 1.275) both;
    ">
        <div style="font-size: 3rem; margin-bottom: 0.4rem;">✅</div>
        <div style="font-family: Syne, sans-serif; font-size: 1.3rem;
                    font-weight: 800; color: #1a3a6b; margin-bottom: 0.3rem;">
            Inputs Saved Successfully!
        </div>
        <div style="color: #4b6cb7; font-size: 0.9rem;">
            Head to the <strong>🚀 Predict</strong> page to run your prediction.
        </div>
    </div>
    <style>
    @keyframes popIn {
        0%   { opacity: 0; transform: scale(0.7); }
        70%  { transform: scale(1.05); }
        100% { opacity: 1; transform: scale(1); }
    }
    </style>
    """, unsafe_allow_html=True)

# ── Summary of saved inputs ───────────────────────────────────────────────────
if st.session_state.get("inputs_saved"):
    st.markdown('<div class="section-title">✅ Currently Saved Inputs</div>', unsafe_allow_html=True)
    sc1, sc2, sc3 = st.columns(3)
    saved = [
        ("Gender",              st.session_state.get("gender", "—")),
        ("Smoker",              st.session_state.get("smoker", "—")),
        ("Age",                 st.session_state.get("age", "—")),
        ("Children",            st.session_state.get("children", "—")),
        ("Claim Amount",        f"₹{st.session_state.get('Claim_Amount', 0):,.0f}"),
        ("Past Consultations",  st.session_state.get("past_consultations", "—")),
        ("Hospital Expenditure",f"₹{st.session_state.get('Hospital_expenditure', 0):,.0f}"),
        ("Annual Salary",       f"₹{st.session_state.get('Anual_Salary', 0):,.0f}"),
        ("Health Score",        f"{st.session_state.get('health_score', '—')} / 10"),
    ]
    for i, (label, val) in enumerate(saved):
        col = [sc1, sc2, sc3][i % 3]
        with col:
            st.markdown(f"""
            <div class="metric-card" style="margin-bottom:0.6rem;">
                <div class="metric-label">{label}</div>
                <div class="metric-value" style="font-size:1.2rem;">{val}</div>
            </div>
            """, unsafe_allow_html=True)

# ── Navigation ────────────────────────────────────────────────────────────────
st.markdown("<br>", unsafe_allow_html=True)
col_nav = st.columns([3,1,3])
with col_nav[1]:
    st.page_link("pages/2_🚀_Predict.py", label="🚀 Go to Predict →", use_container_width=True)
