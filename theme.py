"""
theme.py
--------
Shared Blue & White theme CSS injected across all pages.
"""

import streamlit as st

def inject_theme():
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Syne:wght@600;700;800&family=Inter:wght@400;500;600;700&display=swap');

    /* ── Base ── */
    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
        color: #0f1b2d;
    }

    .stApp {
        background: #f0f6ff;
    }

    /* ── Sidebar ── */
    section[data-testid="stSidebar"] {
        background: #1a3a6b;
    }
    section[data-testid="stSidebar"] * {
        color: #ffffff !important;
    }
    section[data-testid="stSidebar"] .stSelectbox label,
    section[data-testid="stSidebar"] .stNumberInput label,
    section[data-testid="stSidebar"] .stSlider label {
        color: #cfe0ff !important;
        font-weight: 500;
    }
    section[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
        color: #cfe0ff !important;
    }
    section[data-testid="stSidebar"] hr {
        border-color: rgba(255,255,255,0.2) !important;
    }

    /* ── Headings ── */
    h1, h2, h3 {
        font-family: 'Syne', sans-serif;
        color: #0f1b2d;
    }

    /* ── Buttons ── */
    .stButton > button {
        background: #1a56db;
        color: #ffffff !important;
        font-weight: 700;
        border: none;
        border-radius: 10px;
        padding: 0.6rem 1.4rem;
        font-size: 1rem;
        transition: background 0.2s, transform 0.1s;
    }
    .stButton > button:hover {
        background: #1341b0;
        transform: translateY(-1px);
    }

    /* ── Inputs ── */
    .stTextInput input, .stNumberInput input, .stSelectbox div {
        background: #ffffff;
        border: 1.5px solid #c3d9ff;
        border-radius: 8px;
        color: #0f1b2d !important;
    }
    label, .stSelectbox label, .stNumberInput label,
    .stSlider label, .stTextInput label {
        color: #1a3a6b !important;
        font-weight: 600 !important;
        font-size: 0.88rem !important;
    }

    /* ── Metric card ── */
    .metric-card {
        background: #ffffff;
        border: 1.5px solid #c3d9ff;
        border-radius: 16px;
        padding: 1.4rem 1.2rem;
        text-align: center;
        box-shadow: 0 2px 12px rgba(26,86,219,0.08);
    }
    .metric-label {
        font-size: 0.72rem;
        color: #4b6cb7;
        text-transform: uppercase;
        letter-spacing: 0.1em;
        margin-bottom: 0.35rem;
        font-weight: 600;
    }
    .metric-value {
        font-family: 'Syne', sans-serif;
        font-size: 1.9rem;
        font-weight: 800;
        color: #1a56db;
    }

    /* ── Section title ── */
    .section-title {
        font-family: 'Syne', sans-serif;
        font-size: 1.05rem;
        font-weight: 700;
        color: #1a3a6b;
        border-left: 4px solid #1a56db;
        padding-left: 0.75rem;
        margin: 1.6rem 0 0.9rem;
    }

    /* ── Cards ── */
    .info-card {
        background: #ffffff;
        border: 1.5px solid #c3d9ff;
        border-radius: 14px;
        padding: 1.2rem 1.4rem;
        margin-bottom: 0.8rem;
        box-shadow: 0 2px 8px rgba(26,86,219,0.06);
    }
    .info-card p {
        color: #1e3a5f;
        font-size: 0.9rem;
        line-height: 1.6;
        margin: 0;
    }

    /* ── Rec card ── */
    .rec-card {
        background: #eef4ff;
        border: 1px solid #c3d9ff;
        border-radius: 10px;
        padding: 0.85rem 1rem;
        margin-bottom: 0.55rem;
        font-size: 0.9rem;
        line-height: 1.55;
        color: #1a3a6b;
    }

    /* ── Hero banner ── */
    .hero {
        background: linear-gradient(135deg, #1a3a6b 0%, #1a56db 100%);
        border-radius: 20px;
        padding: 3rem 2.5rem;
        text-align: center;
        margin-bottom: 2rem;
        box-shadow: 0 8px 32px rgba(26,86,219,0.18);
    }
    .hero h1 {
        font-family: 'Syne', sans-serif;
        color: #ffffff !important;
        font-size: clamp(1.8rem, 4vw, 2.8rem);
        font-weight: 800;
        margin-bottom: 0.5rem;
    }
    .hero p {
        color: #cfe0ff;
        font-size: 1rem;
        margin: 0;
    }

    /* ── Feature box ── */
    .feature-box {
        background: #ffffff;
        border: 1.5px solid #c3d9ff;
        border-radius: 16px;
        padding: 1.6rem;
        text-align: center;
        box-shadow: 0 2px 12px rgba(26,86,219,0.07);
        height: 100%;
    }
    .feature-box h3 {
        font-family: 'Syne', sans-serif;
        color: #1a3a6b;
        font-size: 1rem;
        margin: 0.6rem 0 0.4rem;
    }
    .feature-box p {
        color: #4b6cb7;
        font-size: 0.85rem;
        line-height: 1.5;
        margin: 0;
    }
    .feature-icon {
        font-size: 2rem;
    }

    /* ── Step badge ── */
    .step-badge {
        background: #1a56db;
        color: white;
        border-radius: 50%;
        width: 32px; height: 32px;
        display: inline-flex;
        align-items: center; justify-content: center;
        font-weight: 700; font-size: 0.9rem;
        margin-right: 0.5rem;
    }

    /* ── Tabs ── */
    .stTabs [data-baseweb="tab-list"] { gap: 6px; }
    .stTabs [data-baseweb="tab"] {
        background: #e8f0fe;
        border-radius: 8px 8px 0 0;
        border: 1.5px solid #c3d9ff;
        color: #1a3a6b;
        font-weight: 600;
    }
    .stTabs [aria-selected="true"] {
        background: #1a56db !important;
        color: #ffffff !important;
        border-color: #1a56db !important;
    }

    /* ── Divider ── */
    hr { border-color: #c3d9ff; }

    /* ── Streamlit alerts ── */
    .stAlert { border-radius: 10px; }

    /* ── Link buttons ── */
    .stLinkButton a {
        background: #eef4ff !important;
        color: #1a56db !important;
        border: 1.5px solid #c3d9ff !important;
        border-radius: 8px;
        font-weight: 600;
    }
    .stLinkButton a:hover {
        background: #1a56db !important;
        color: #ffffff !important;
    }

    /* ── Plotly chart bg ── */
    .js-plotly-plot { border-radius: 12px; }

    /* ── Download button ── */
    .stDownloadButton > button {
        background: #0e9f6e !important;
        color: #ffffff !important;
        font-weight: 700;
        border-radius: 10px;
    }
    .stDownloadButton > button:hover {
        background: #057a55 !important;
    }
    </style>
    """, unsafe_allow_html=True)
