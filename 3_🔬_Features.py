"""
pages/3_🔬_Features.py — Page 4: SHAP, What-If Simulator, PDF Report
"""

import streamlit as st
import io

st.set_page_config(
    page_title="Features — Insurance Predictor",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="expanded",
)

import sys
sys.path.append(".")
from theme import inject_theme
import model_handler as mh
import recommendation as rec
from model_handler import FEATURE_LABELS, FEATURE_RANGES, FEATURE_NAMES

inject_theme()

import plotly.graph_objects as go
import plotly.express as px

# ── Header ────────────────────────────────────────────────────────────────────
st.markdown("""
<div style="background:linear-gradient(135deg,#1a3a6b,#1a56db);
            border-radius:16px; padding:2rem 2.5rem; margin-bottom:1.5rem;">
    <h1 style="color:#fff;margin:0;font-family:Syne,sans-serif;">🔬 Advanced Features</h1>
    <p style="color:#cfe0ff;margin:0.3rem 0 0;">
        SHAP Explainability · What-If Simulator · PDF Report Download
    </p>
</div>
""", unsafe_allow_html=True)

# ── Guard ─────────────────────────────────────────────────────────────────────
if not st.session_state.get("result"):
    st.warning("⚠️ Please run a prediction on the **🚀 Predict** page first.")
    st.stop()

result      = st.session_state["result"]
user_inputs = st.session_state["user_inputs"]
model       = st.session_state.get("model")
if not model:
    model = mh.load_insurance_model()
    st.session_state["model"] = model

# ── Tabs ──────────────────────────────────────────────────────────────────────
tab1, tab2, tab3 = st.tabs(["🧠 SHAP Explainability", "🔀 What-If Simulator", "📄 PDF Report"])


# ── SHAP Tab ──────────────────────────────────────────────────────────────────
with tab1:
    st.markdown('<div class="section-title">🧠 What Drove Your Prediction?</div>', unsafe_allow_html=True)
    st.markdown("""
    <div class="info-card">
        <p>SHAP (SHapley Additive exPlanations) shows how much each feature
        <strong>pushed your predicted charge up or down</strong>.
        🔴 Red bars increase your premium · 🟢 Green bars decrease it.</p>
    </div>
    """, unsafe_allow_html=True)

    shap_vals, feat_names = mh.get_shap_values(model, result["input_df"])

    if shap_vals is not None:
        labels = [FEATURE_LABELS[f] for f in feat_names]
        colors = ["#e74c3c" if v > 0 else "#27ae60" for v in shap_vals]

        fig = go.Figure(go.Bar(
            x=shap_vals, y=labels,
            orientation="h",
            marker_color=colors,
            text=[f"₹{v:+.0f}" for v in shap_vals],
            textposition="outside",
            textfont=dict(color="#0f1b2d", size=12),
        ))
        fig.update_layout(
            title=dict(text="SHAP Values — Impact on Predicted Charge (₹)", font=dict(color="#1a3a6b", size=15)),
            xaxis_title="SHAP Value (₹ impact)",
            xaxis=dict(color="#1a3a6b", gridcolor="#dce9ff"),
            yaxis=dict(color="#1a3a6b"),
            paper_bgcolor="#ffffff",
            plot_bgcolor="#f0f6ff",
            font=dict(color="#1a3a6b"),
            height=360,
            margin=dict(l=20, r=60, t=50, b=20),
        )
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("ℹ️ Install **shap** (`pip install shap`) for full SHAP waterfall charts. Showing built-in feature importances instead.")
        fi = mh.get_feature_importances(model)
        fig = go.Figure(go.Bar(
            x=fi["importance"], y=fi["label"],
            orientation="h",
            marker_color="#1a56db",
            text=[f"{v:.3f}" for v in fi["importance"]],
            textposition="outside",
            textfont=dict(color="#0f1b2d", size=12),
        ))
        fig.update_layout(
            title=dict(text="Model Feature Importances", font=dict(color="#1a3a6b", size=15)),
            xaxis_title="Importance Score",
            xaxis=dict(color="#1a3a6b", gridcolor="#dce9ff"),
            yaxis=dict(color="#1a3a6b"),
            paper_bgcolor="#ffffff",
            plot_bgcolor="#f0f6ff",
            font=dict(color="#1a3a6b"),
            height=360,
            margin=dict(l=20, r=60, t=50, b=20),
        )
        st.plotly_chart(fig, use_container_width=True)

    # Feature value table
    st.markdown('<div class="section-title">📋 Your Input Values</div>', unsafe_allow_html=True)
    import pandas as pd
    rows = []
    for f in FEATURE_NAMES:
        val = user_inputs[f]
        if f in ("Claim_Amount", "Hospital_expenditure", "Anual_Salary"):
            display = f"₹{val:,.0f}"
        else:
            display = str(int(val))
        rows.append({"Feature": FEATURE_LABELS[f], "Your Value": display})
    st.dataframe(pd.DataFrame(rows), use_container_width=True, hide_index=True)


# ── What-If Tab ───────────────────────────────────────────────────────────────
with tab2:
    st.markdown('<div class="section-title">🔀 Explore How Changes Affect Your Premium</div>',
                unsafe_allow_html=True)
    st.markdown("""
    <div class="info-card">
        <p>Select a feature and move the slider to see how your predicted charge changes in real time.
        The chart below shows the sensitivity of all features at once.</p>
    </div>
    """, unsafe_allow_html=True)

    # Always rebuild base_inputs fresh from session_state — never from cached result
    base_inputs = {k: st.session_state["user_inputs"][k] for k in FEATURE_NAMES}

    # Base prediction: run fresh from model, not from session_state result
    base_pred = float(model.predict(mh.build_input_df(base_inputs))[0])
    base_pred = max(0.0, base_pred)

    feat_choice = st.selectbox(
        "Select a feature to vary:",
        options=FEATURE_NAMES,
        format_func=lambda f: FEATURE_LABELS[f],
        key="whatif_feat_select",
    )

    lo, hi   = FEATURE_RANGES[feat_choice]
    base_val = base_inputs[feat_choice]
    step     = max(1.0, float((hi - lo) / 100))

    new_val = st.slider(
        f"Adjust  {FEATURE_LABELS[feat_choice]}",
        min_value=float(lo), max_value=float(hi),
        value=float(base_val), step=step,
        key=f"whatif_slider_{feat_choice}",
    )

    # Always compute new prediction live from slider value
    modified              = dict(base_inputs)
    modified[feat_choice] = new_val
    new_pred              = float(model.predict(mh.build_input_df(modified))[0])
    new_pred              = max(0.0, new_pred)
    delta                 = new_pred - base_pred
    delta_pct             = (delta / base_pred * 100) if base_pred > 0 else 0

    wc1, wc2, wc3 = st.columns(3)
    wc1.metric("Base Prediction",  f"₹{base_pred:,.0f}")
    wc2.metric("New Prediction",   f"₹{new_pred:,.0f}")
    wc3.metric("Change",           f"₹{delta:+,.0f}", f"{delta_pct:+.1f}%")

    st.markdown("---")
    st.markdown("**📊 Full Sensitivity — All Features (±40%)**")

    # Simulate using modified inputs so chart reflects current slider state
    sim_inputs = dict(base_inputs)
    sim_inputs[feat_choice] = new_val
    df_sim = mh.simulate_scenarios(model, base_inputs)
    fig2 = px.line(
        df_sim, x="Change (%)", y="Prediction",
        color="Feature", markers=True,
        color_discrete_sequence=["#1a56db","#e74c3c","#27ae60","#f39c12","#8e44ad"],
    )
    fig2.add_hline(
        y=base_pred, line_dash="dash", line_color="#7f8c8d",
        annotation_text="Your baseline",
        annotation_font_color="#1a3a6b",
        annotation_position="top right",
    )
    fig2.update_layout(
        xaxis_title="Feature Change (%)",
        yaxis_title="Predicted Charge (₹)",
        xaxis=dict(color="#1a3a6b", gridcolor="#dce9ff"),
        yaxis=dict(color="#1a3a6b", gridcolor="#dce9ff"),
        paper_bgcolor="#ffffff",
        plot_bgcolor="#f0f6ff",
        font=dict(color="#1a3a6b"),
        legend=dict(bgcolor="#ffffff", bordercolor="#c3d9ff", borderwidth=1),
        height=420,
        margin=dict(l=20, r=20, t=30, b=20),
    )
    st.plotly_chart(fig2, use_container_width=True)


# ── PDF Tab ───────────────────────────────────────────────────────────────────
with tab3:
    st.markdown('<div class="section-title">📄 Download Your Prediction Report</div>',
                unsafe_allow_html=True)
    st.markdown("""
    <div class="info-card">
        <p>Generate a professionally formatted PDF containing your predicted charge,
        risk category, input profile, and personalised recommendations. 
        Great for sharing with your insurance advisor.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Build PDF immediately — single button, no rerun issue
    def build_pdf(result, user_inputs):
        try:
            from reportlab.lib.pagesizes import A4
            from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
            from reportlab.lib.units import cm
            from reportlab.lib import colors
            from reportlab.platypus import (
                SimpleDocTemplate, Paragraph, Spacer,
                Table, TableStyle, HRFlowable
            )

            buffer = io.BytesIO()
            doc    = SimpleDocTemplate(buffer, pagesize=A4,
                                       rightMargin=2*cm, leftMargin=2*cm,
                                       topMargin=2*cm, bottomMargin=2*cm)
            styles = getSampleStyleSheet()

            BLUE  = colors.HexColor("#1a56db")
            LBLUE = colors.HexColor("#eef4ff")
            DBLUE = colors.HexColor("#1a3a6b")

            title_style = ParagraphStyle("T", parent=styles["Title"],
                fontSize=20, textColor=DBLUE, spaceAfter=4)
            h2_style    = ParagraphStyle("H2", parent=styles["Heading2"],
                fontSize=13, textColor=BLUE, spaceBefore=14, spaceAfter=4)
            body_style  = ParagraphStyle("B", parent=styles["Normal"],
                fontSize=10, leading=15, spaceAfter=4, textColor=colors.HexColor("#1e3a5f"))
            footer_style = ParagraphStyle("F", parent=styles["Normal"],
                fontSize=8, textColor=colors.grey)

            story = []

            # Title block
            story.append(Paragraph("Insurance Charges Prediction Report", title_style))
            story.append(Paragraph("AI-Powered Premium Estimation · Final Year Project", body_style))
            story.append(HRFlowable(width="100%", thickness=2, color=BLUE, spaceAfter=14))

            # Prediction summary
            charge = result["predicted_charge"]
            tier   = result["risk_tier"]
            annual = user_inputs["Anual_Salary"]
            pct    = (charge / annual * 100) if annual > 0 else 0

            story.append(Paragraph("Prediction Summary", h2_style))
            summary_data = [
                ["Metric",                  "Value"],
                ["Estimated Annual Charge", f"Rs. {charge:,.2f}"],
                ["Risk Category",           tier],
                ["% of Annual Salary",      f"{pct:.1f} %"],
            ]
            t = Table(summary_data, colWidths=[8*cm, 8*cm])
            t.setStyle(TableStyle([
                ("BACKGROUND",     (0,0),(-1,0), BLUE),
                ("TEXTCOLOR",      (0,0),(-1,0), colors.white),
                ("FONTNAME",       (0,0),(-1,0), "Helvetica-Bold"),
                ("FONTSIZE",       (0,0),(-1,-1), 10),
                ("ROWBACKGROUNDS", (0,1),(-1,-1), [LBLUE, colors.white]),
                ("GRID",           (0,0),(-1,-1), 0.5, colors.HexColor("#c3d9ff")),
                ("TOPPADDING",     (0,0),(-1,-1), 6),
                ("BOTTOMPADDING",  (0,0),(-1,-1), 6),
            ]))
            story.append(t)

            # Input profile
            story.append(Paragraph("Your Input Profile", h2_style))
            input_data = [["Feature", "Your Value"]]
            for feat in FEATURE_NAMES:
                val = user_inputs[feat]
                if feat in ("Claim_Amount","Hospital_expenditure","Anual_Salary"):
                    display = f"Rs. {val:,.0f}"
                else:
                    display = str(int(val))
                input_data.append([FEATURE_LABELS[feat], display])
            # Add extra context
            input_data.append(["Age",          str(user_inputs.get("age","—"))])
            input_data.append(["Smoker",       user_inputs.get("smoker","—")])
            input_data.append(["Gender",       user_inputs.get("gender","—")])
            input_data.append(["Health Score", f"{user_inputs.get('health_score','—')} / 10"])

            t2 = Table(input_data, colWidths=[8*cm, 8*cm])
            t2.setStyle(TableStyle([
                ("BACKGROUND",     (0,0),(-1,0), BLUE),
                ("TEXTCOLOR",      (0,0),(-1,0), colors.white),
                ("FONTNAME",       (0,0),(-1,0), "Helvetica-Bold"),
                ("FONTSIZE",       (0,0),(-1,-1), 10),
                ("ROWBACKGROUNDS", (0,1),(-1,-1), [LBLUE, colors.white]),
                ("GRID",           (0,0),(-1,-1), 0.5, colors.HexColor("#c3d9ff")),
                ("TOPPADDING",     (0,0),(-1,-1), 5),
                ("BOTTOMPADDING",  (0,0),(-1,-1), 5),
            ]))
            story.append(t2)

            # Recommendations
            story.append(Paragraph("Key Recommendations", h2_style))
            for r in result["recommendations"]:
                clean = r.replace("**","")
                story.append(Paragraph(f"• {clean}", body_style))

            story.append(Paragraph("Recommended Insurance Plan", h2_style))
            story.append(Paragraph(rec.get_plan_recommendation(tier), body_style))

            # Personalised advice
            story.append(Paragraph("Personalised Health Advice", h2_style))
            suggestions = rec.get_personalized_suggestions(
                user_inputs.get("age", 30),
                user_inputs.get("smoker", "No"),
                user_inputs.get("health_score", 7),
            )
            if suggestions:
                for s in suggestions:
                    clean = s.replace("**","")
                    story.append(Paragraph(f"• {clean}", body_style))
            else:
                story.append(Paragraph("• Your profile looks great! Keep up the healthy lifestyle.", body_style))

            # Footer
            story.append(Spacer(1, 20))
            story.append(HRFlowable(width="100%", thickness=0.5, color=colors.grey))
            story.append(Paragraph(
                "This report is generated by an AI model for informational purposes only. "
                "Please consult a licensed insurance advisor before making any financial decisions.",
                footer_style
            ))

            doc.build(story)
            return buffer.getvalue()

        except ImportError:
            st.warning("⚠️ Install **reportlab** (`pip install reportlab`) for PDF generation.")
            text = (
                f"Insurance Prediction Report\n"
                f"===========================\n"
                f"Predicted Charge : Rs. {result['predicted_charge']:,.2f}\n"
                f"Risk Category    : {result['risk_tier']}\n\n"
                f"Recommendations:\n" +
                "\n".join(f"  - {r}" for r in result["recommendations"])
            )
            return text.encode("utf-8")

    pdf_bytes = build_pdf(result, user_inputs)

    # Preview card
    charge = result["predicted_charge"]
    tier   = result["risk_tier"]
    pc1, pc2 = st.columns(2)
    with pc1:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">Report Contains</div>
            <div style="color:#1a3a6b; font-size:0.9rem; margin-top:0.5rem; text-align:left; line-height:1.8;">
                ✅ Predicted Charge: <strong>₹{charge:,.0f}</strong><br>
                ✅ Risk Category: <strong>{tier}</strong><br>
                ✅ Full Input Profile<br>
                ✅ Key Recommendations<br>
                ✅ Personalised Health Advice<br>
                ✅ Recommended Insurance Plan
            </div>
        </div>""", unsafe_allow_html=True)
    with pc2:
        st.markdown("<br>", unsafe_allow_html=True)
        st.download_button(
            label="📥 Download Insurance_Prediction_Report.pdf",
            data=pdf_bytes,
            file_name="Insurance_Prediction_Report.pdf",
            mime="application/pdf",
            use_container_width=True,
        )
        st.markdown("""
        <p style="color:#4b6cb7; font-size:0.8rem; text-align:center; margin-top:0.5rem;">
        The file will be saved to your browser's Downloads folder.
        </p>""", unsafe_allow_html=True)
