from pathlib import Path

import joblib
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st


# ============================================================
# PAGE CONFIGURATION
# ============================================================
st.set_page_config(
    page_title="CLV Intelligence | Customer Analytics",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ============================================================
# DESIGN SYSTEM
# ============================================================
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@500;600;700;800&display=swap');

    :root {
        --ink: #17243A;
        --muted: #718096;
        --navy: #10233F;
        --navy-2: #193A5B;
        --teal: #0D9488;
        --teal-dark: #087F75;
        --aqua: #DDF7F2;
        --canvas: #F3F6FA;
        --line: #E5EBF2;
        --white: #FFFFFF;
    }

    html, body, [class*="css"] {
        font-family: 'DM Sans', 'Segoe UI', sans-serif;
    }

    .stApp {
        background:
            radial-gradient(circle at 88% 2%, rgba(13,148,136,0.08), transparent 24rem),
            var(--canvas);
        color: var(--ink);
    }

    [data-testid="stHeader"] {
        background: rgba(243,246,250,0.86);
    }

    .block-container {
        max-width: 1440px;
        padding-top: 3.35rem !important;
        padding-bottom: 2.5rem;
    }

    .page-header {
        padding-top: 0.55rem;
        margin-bottom: 0.35rem;
    }

    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #10233F 0%, #142D4A 62%, #173B55 100%);
        border-right: 1px solid rgba(255,255,255,0.08);
    }

    [data-testid="stSidebar"] * {
        color: #EAF2FA;
    }

    [data-testid="stSidebar"] [data-testid="stRadio"] label {
        padding: 0.48rem 0.62rem;
        border-radius: 0.65rem;
    }

    [data-testid="stSidebar"] [data-testid="stRadio"] label:hover {
        background: rgba(255,255,255,0.08);
    }

    [data-testid="stSidebar"] hr {
        border-color: rgba(255,255,255,0.14);
    }

    .brand-lockup {
        display: flex;
        align-items: center;
        gap: 0.75rem;
        padding: 0.4rem 0 1rem 0;
    }

    .brand-mark {
        width: 42px;
        height: 42px;
        border-radius: 13px;
        display: flex;
        align-items: center;
        justify-content: center;
        color: white;
        font-size: 1.2rem;
        font-weight: 800;
        background: linear-gradient(145deg, #22B8A8, #087F75);
        box-shadow: 0 8px 20px rgba(13,148,136,0.30);
    }

    .brand-name {
        color: #FFFFFF;
        font-family: 'Manrope', sans-serif;
        font-size: 1.05rem;
        line-height: 1.2;
        font-weight: 800;
    }

    .brand-sub {
        color: #AFC3D8;
        font-size: 0.72rem;
        margin-top: 0.2rem;
    }

    .sidebar-label {
        color: #8FAAC4;
        font-size: 0.67rem;
        font-weight: 700;
        letter-spacing: 0.15em;
        margin: 1.2rem 0 0.5rem 0.25rem;
    }

    .sidebar-model {
        background: rgba(255,255,255,0.08);
        border: 1px solid rgba(255,255,255,0.12);
        border-radius: 13px;
        padding: 0.85rem 0.9rem;
        margin-top: 0.5rem;
    }

    .sidebar-model small {
        display: block;
        color: #9FB6CC;
        font-size: 0.7rem;
        margin-bottom: 0.25rem;
    }

    .sidebar-model strong {
        color: #FFFFFF;
        font-size: 0.88rem;
    }

    .page-kicker {
        color: var(--teal-dark);
        font-size: 0.72rem;
        font-weight: 800;
        letter-spacing: 0.16em;
        text-transform: uppercase;
        line-height: 1.5;
        margin-top: 0.15rem;
        margin-bottom: 0.6rem;
    }

    .page-title {
        color: var(--ink);
        font-family: 'Manrope', sans-serif;
        font-size: clamp(1.9rem, 3vw, 2.6rem);
        font-weight: 800;
        letter-spacing: -0.055em;
        line-height: 1.12;
        margin: 0;
    }

    .page-subtitle {
        color: var(--muted);
        font-size: 0.98rem;
        margin-top: 0.55rem;
        margin-bottom: 1.4rem;
    }

    .hero {
        position: relative;
        overflow: hidden;
        border-radius: 23px;
        padding: 2rem 2.15rem;
        color: #FFFFFF;
        background: linear-gradient(112deg, #10233F 0%, #1A4664 63%, #0D9488 125%);
        box-shadow: 0 15px 34px rgba(16,35,63,0.16);
        margin: 1rem 0 1.25rem 0;
    }

    .hero:after {
        content: "";
        position: absolute;
        width: 260px;
        height: 260px;
        border-radius: 50%;
        right: -65px;
        top: -125px;
        border: 1px solid rgba(255,255,255,0.16);
        box-shadow: 0 0 0 30px rgba(255,255,255,0.035),
                    0 0 0 68px rgba(255,255,255,0.025);
    }

    .hero-kicker {
        color: #8EE3D7;
        font-size: 0.72rem;
        font-weight: 800;
        letter-spacing: 0.16em;
        text-transform: uppercase;
        margin-bottom: 0.65rem;
    }

    .hero-title {
        position: relative;
        z-index: 1;
        color: #FFFFFF;
        font-family: 'Manrope', sans-serif;
        font-size: clamp(1.35rem, 2.5vw, 2rem);
        font-weight: 800;
        letter-spacing: -0.035em;
        line-height: 1.2;
        max-width: 760px;
        margin-bottom: 0.55rem;
    }

    .hero-copy {
        position: relative;
        z-index: 1;
        color: #D6E5EF;
        font-size: 0.93rem;
        line-height: 1.65;
        max-width: 760px;
        margin: 0;
    }

    .hero-pill {
        display: inline-block;
        position: relative;
        z-index: 1;
        margin-top: 1.15rem;
        padding: 0.38rem 0.72rem;
        border-radius: 999px;
        color: #D9FFF8;
        background: rgba(255,255,255,0.11);
        border: 1px solid rgba(255,255,255,0.18);
        font-size: 0.72rem;
        font-weight: 700;
    }

    .section-heading {
        color: var(--ink);
        font-family: 'Manrope', sans-serif;
        font-size: 1.15rem;
        font-weight: 800;
        letter-spacing: -0.025em;
        margin: 1.2rem 0 0.25rem 0;
    }

    .section-caption {
        color: var(--muted);
        font-size: 0.83rem;
        margin-bottom: 0.9rem;
    }

    .kpi-card {
        background: #FFFFFF;
        border: 1px solid var(--line);
        border-radius: 17px;
        padding: 1.05rem 1.15rem 1rem 1.15rem;
        min-height: 132px;
        box-shadow: 0 6px 20px rgba(22,42,67,0.045);
        position: relative;
        overflow: hidden;
    }

    .kpi-card:before {
        content: "";
        position: absolute;
        top: 0;
        left: 0;
        width: 100%;
        height: 3px;
        background: linear-gradient(90deg, #0D9488, #5CCFC0);
    }

    .kpi-label {
        color: #78869A;
        font-size: 0.73rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.08em;
    }

    .kpi-value {
        color: var(--ink);
        font-family: 'Manrope', sans-serif;
        font-size: clamp(1.35rem, 2vw, 1.8rem);
        font-weight: 800;
        letter-spacing: -0.045em;
        margin-top: 0.55rem;
        line-height: 1.15;
    }

    .kpi-note {
        color: #0D9488;
        font-size: 0.74rem;
        font-weight: 700;
        margin-top: 0.48rem;
    }

    .surface {
        background: #FFFFFF;
        border: 1px solid var(--line);
        border-radius: 17px;
        padding: 1.05rem 1.15rem;
        box-shadow: 0 6px 20px rgba(22,42,67,0.04);
    }

    .surface-title {
        color: var(--ink);
        font-family: 'Manrope', sans-serif;
        font-weight: 800;
        font-size: 0.98rem;
        margin-bottom: 0.4rem;
    }

    .surface-copy {
        color: var(--muted);
        font-size: 0.84rem;
        line-height: 1.6;
    }

    .winner-card {
        background: linear-gradient(120deg, #E7FAF6, #F4FCFA);
        border: 1px solid #B8E9DF;
        border-left: 4px solid #0D9488;
        border-radius: 15px;
        padding: 1rem 1.15rem;
        margin: 0.65rem 0 1rem 0;
    }

    .winner-title {
        color: #0B6B63;
        font-weight: 800;
        font-size: 0.92rem;
        margin-bottom: 0.25rem;
    }

    .winner-copy {
        color: #416F6B;
        font-size: 0.82rem;
        line-height: 1.55;
    }

    .result-card {
        background: linear-gradient(120deg, #E4FAF5 0%, #F4FCFA 100%);
        border: 1px solid #A9E4D9;
        border-radius: 20px;
        padding: 1.4rem 1.55rem;
        margin: 1rem 0;
    }

    .result-label {
        color: #28766E;
        text-transform: uppercase;
        letter-spacing: 0.11em;
        font-size: 0.72rem;
        font-weight: 800;
    }

    .result-number {
        color: #075E57;
        font-family: 'Manrope', sans-serif;
        font-size: clamp(2rem, 4vw, 2.8rem);
        font-weight: 800;
        letter-spacing: -0.06em;
        margin: 0.25rem 0;
    }

    .result-foot {
        color: #4C7F79;
        font-size: 0.8rem;
    }

    .small-chip {
        display: inline-block;
        padding: 0.32rem 0.62rem;
        border-radius: 999px;
        background: #E5F6F3;
        color: #087F75;
        font-size: 0.7rem;
        font-weight: 800;
        margin: 0.2rem 0.25rem 0.2rem 0;
    }

    .footer {
        color: #8794A7;
        text-align: center;
        font-size: 0.75rem;
        padding: 1.2rem 0 0.4rem 0;
    }

    div.stButton > button[kind="primary"] {
        background: linear-gradient(105deg, #0D9488, #087F75);
        color: #FFFFFF;
        border: 0;
        border-radius: 11px;
        min-height: 3.05rem;
        font-weight: 800;
        box-shadow: 0 7px 17px rgba(13,148,136,0.20);
        transition: all 0.18s ease;
    }

    div.stButton > button[kind="primary"]:hover {
        background: linear-gradient(105deg, #087F75, #066B64);
        color: #FFFFFF;
        border: 0;
        transform: translateY(-1px);
        box-shadow: 0 10px 20px rgba(13,148,136,0.24);
    }

    div.stButton > button[kind="secondary"] {
        border-radius: 10px;
        border: 1px solid #D5E0EA;
        color: #30445D;
    }

    [data-testid="stNumberInput"] input {
        background: #FAFCFE;
    }

    [data-testid="stNumberInput"] label,
    [data-testid="stTextInput"] label {
        color: #34465E;
        font-weight: 600;
    }

    [data-testid="stDataFrame"] {
        border: 1px solid var(--line);
        border-radius: 12px;
        overflow: hidden;
    }

    div[data-baseweb="tab-list"] {
        gap: 0.4rem;
    }

    button[data-baseweb="tab"] {
        border-radius: 9px 9px 0 0;
    }

    .stAlert {
        border-radius: 12px;
    }

    @media (max-width: 720px) {
        .block-container {
            padding-top: 2.2rem !important;
        }

        .page-header {
            padding-top: 0.35rem;
        }
        .hero {
            padding: 1.45rem;
        }
        .kpi-card {
            min-height: 115px;
        }
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# MODEL ARTIFACTS
# Supports either /models or /notebooks/models.
# ============================================================
BASE_DIR = Path(__file__).resolve().parent

MODEL_PATHS = [
    BASE_DIR / "models" / "random_forest_clv.pkl",
    BASE_DIR / "notebooks" / "models" / "random_forest_clv.pkl",
]
FEATURE_PATHS = [
    BASE_DIR / "models" / "clv_features.pkl",
    BASE_DIR / "notebooks" / "models" / "clv_features.pkl",
]

EXPECTED_FEATURES = [
    "Recency",
    "Frequency",
    "Monetary",
    "Tenure",
    "TotalQuantity",
    "ProductDiversity",
    "AveragePurchaseValue",
]

# Metrics are transcribed from the current model comparison results.
MODEL_RESULTS = pd.DataFrame(
    {
        "Model": ["Linear Regression", "Decision Tree", "Random Forest"],
        "MAE": [585.5306, 749.1423, 544.97],
        "RMSE": [3140.9039, 3089.66, 3007.20],
        "R²": [0.4297, 0.4617, 0.5158],
    }
)

MODEL_COLORS = {
    "Linear Regression": "#9AAFC3",
    "Decision Tree": "#E3A24D",
    "Random Forest": "#0D9488",
}


def first_existing(paths):
    for path in paths:
        if path.exists():
            return path
    return None


@st.cache_resource
def load_artifacts(model_path, feature_path):
    loaded_model = joblib.load(model_path)
    loaded_features = joblib.load(feature_path)
    return loaded_model, list(loaded_features)


model_file = first_existing(MODEL_PATHS)
features_file = first_existing(FEATURE_PATHS)

if model_file is None or features_file is None:
    st.error(
        "The model artifacts were not found. Keep `random_forest_clv.pkl` "
        "and `clv_features.pkl` inside either the root `models/` folder "
        "or `notebooks/models/`."
    )
    st.stop()

try:
    model, feature_names = load_artifacts(str(model_file), str(features_file))
except Exception as exc:
    st.error(f"Could not load the saved model files: {exc}")
    st.stop()

if feature_names != EXPECTED_FEATURES:
    st.error(
        "The feature list in `clv_features.pkl` does not match the expected "
        "training features. Please verify the saved feature order from the notebook."
    )
    st.stop()


# ============================================================
# HELPER FUNCTIONS
# ============================================================
def money(value):
    return f"£{value:,.2f}"


def page_heading(kicker, title, subtitle):
    st.markdown(
        f'''
        <div class="page-header">
            <div class="page-kicker">{kicker}</div>
            <div class="page-title">{title}</div>
            <div class="page-subtitle">{subtitle}</div>
        </div>
        ''',
        unsafe_allow_html=True,
    )


def kpi_card(label, value, note):
    st.markdown(
        f"""
        <div class="kpi-card">
            <div class="kpi-label">{label}</div>
            <div class="kpi-value">{value}</div>
            <div class="kpi-note">{note}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def chart_layout(fig, height=340):
    fig.update_layout(
        template="plotly_white",
        height=height,
        paper_bgcolor="rgba(255,255,255,0)",
        plot_bgcolor="rgba(255,255,255,0)",
        font=dict(family="DM Sans, sans-serif", color="#52647A"),
        margin=dict(l=12, r=12, t=52, b=12),
        title=dict(font=dict(size=15, color="#17243A")),
        xaxis=dict(showgrid=False, zeroline=False),
        yaxis=dict(gridcolor="#EAF0F5", zeroline=False),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
    )
    return fig


# ============================================================
# SIDEBAR NAVIGATION
# ============================================================
with st.sidebar:
    st.markdown(
        """
        <div class="brand-lockup">
            <div class="brand-mark">CLV</div>
            <div>
                <div class="brand-name">CLV Intelligence</div>
                <div class="brand-sub">Customer analytics platform</div>
            </div>
        </div>
        <hr>
        <div class="sidebar-label">WORKSPACE</div>
        """,
        unsafe_allow_html=True,
    )

    page = st.radio(
        "Navigation",
        ["Overview", "Predict CLV", "Model Insights"],
        label_visibility="collapsed",
    )

    st.markdown("---")
    st.markdown('<div class="sidebar-label">DEPLOYED MODEL</div>', unsafe_allow_html=True)
    st.markdown(
        """
        <div class="sidebar-model">
            <small>ACTIVE REGRESSOR</small>
            <strong>🌲 Random Forest</strong>
            <div style="color:#AFC3D8;font-size:0.72rem;margin-top:0.35rem;">
                100 trees · Saved model loaded
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.markdown("---")
    st.caption("Predictive Analysis Project")
    st.caption("Online Retail customer dataset")


# ============================================================
# OVERVIEW PAGE
# ============================================================
if page == "Overview":
    page_heading(
        "CUSTOMER ANALYTICS / PROJECT OVERVIEW",
        "See the value behind every customer.",
        "A machine-learning application for estimating customer spending over a future evaluation period.",
    )

    st.markdown(
        """
        <div class="hero">
            <div class="hero-kicker">CUSTOMER LIFETIME VALUE · PREDICTIVE ANALYTICS</div>
            <div class="hero-title">Understand customer behaviour. Estimate what comes next.</div>
            <p class="hero-copy">
                This project transforms historical transaction records into customer-level
                behavioural features and uses a trained regression model to estimate
                future customer spending.
            </p>
            <span class="hero-pill">FINAL MODEL · RANDOM FOREST REGRESSOR</span>
        </div>
        """,
        unsafe_allow_html=True,
    )

    metrics = st.columns(4)
    with metrics[0]:
        kpi_card("CUSTOMER PROFILES", "3,148", "Customer-level modelling records")
    with metrics[1]:
        kpi_card("MODEL FEATURES", "7", "RFM and purchase behaviour")
    with metrics[2]:
        kpi_card("ALGORITHMS TESTED", "3", "Regression models compared")
    with metrics[3]:
        kpi_card("BEST TEST R²", "0.5158", "Random Forest")

    st.markdown('<div class="section-heading">Project at a glance</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="section-caption">From transaction history to a future-spending estimate.</div>',
        unsafe_allow_html=True,
    )

    left, right = st.columns([1.08, 0.92], gap="large")

    with left:
        st.markdown(
            """
            <div class="surface">
                <div class="surface-title">The modelling workflow</div>
                <div class="surface-copy">
                    <b>01 · Data preparation</b><br>
                    Clean transaction records and calculate transaction revenue.<br><br>
                    <b>02 · Customer features</b><br>
                    Aggregate each customer's purchase history into seven predictive features.<br><br>
                    <b>03 · Model evaluation</b><br>
                    Compare Linear Regression, Decision Tree and Random Forest on a held-out test set.<br><br>
                    <b>04 · Prediction</b><br>
                    Use the selected Random Forest model to estimate future customer spending.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with right:
        st.markdown(
            """
            <div class="surface">
                <div class="surface-title">Prediction timeline</div>
                <div class="small-chip">OBSERVATION PERIOD</div>
                <div style="font-size:1.05rem;font-weight:800;color:#17243A;margin:0.25rem 0;">
                    Dec 2010 – Jul 2011
                </div>
                <div class="surface-copy">
                    Customer behaviour is summarised using historical purchasing activity.
                </div>
                <div style="height:1px;background:#E7EDF3;margin:1rem 0;"></div>
                <div class="small-chip">FUTURE TARGET PERIOD</div>
                <div style="font-size:1.05rem;font-weight:800;color:#087F75;margin:0.25rem 0;">
                    01 Aug – 24 Oct 2011
                </div>
                <div class="surface-copy">
                    The model target is each customer's spending during this later period.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown('<div class="section-heading">Selected model</div>', unsafe_allow_html=True)
    st.markdown(
        """
        <div class="winner-card">
            <div class="winner-title">✦ Random Forest Regressor was selected as the final model.</div>
            <div class="winner-copy">
                It recorded the lowest MAE (£544.97), the lowest RMSE (£3,007.20)
                and the highest R² score (0.5158) among the three evaluated models.
                It is the model loaded by the prediction application.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    a, b, c = st.columns(3)
    with a:
        kpi_card("MAE", "£544.97", "Lowest average absolute error")
    with b:
        kpi_card("RMSE", "£3,007.20", "Lowest root mean squared error")
    with c:
        kpi_card("R² SCORE", "0.5158", "Highest variance explained")


# ============================================================
# PREDICTION PAGE
# ============================================================
elif page == "Predict CLV":
    page_heading(
        "MODEL INFERENCE / CUSTOMER PROFILE",
        "Predict future customer spending.",
        "Enter a customer's historical purchasing behaviour to generate a model estimate.",
    )

    st.markdown(
        """
        <div class="hero">
            <div class="hero-kicker">RANDOM FOREST · CUSTOMER PREDICTION</div>
            <div class="hero-title">Build a customer profile.</div>
            <p class="hero-copy">
                Provide the customer's activity during the observation period.
                Average purchase value is calculated automatically from historical
                spending and purchase frequency, matching the notebook's feature engineering.
            </p>
            <span class="hero-pill">7 MODEL FEATURES · 6 DIRECT INPUTS + 1 DERIVED FEATURE</span>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown('<div class="section-heading">Customer behaviour</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="section-caption">Use non-negative values. Monetary values are entered in pounds (£).</div>',
        unsafe_allow_html=True,
    )

    input_left, input_right = st.columns(2, gap="large")

    with input_left:
        with st.container(border=True):
            st.markdown("#### 🛍️ Purchase activity")
            recency = st.number_input(
                "Recency (days)",
                min_value=0,
                value=30,
                step=1,
                help="Days since the customer's last purchase at the snapshot date.",
                key="recency_input",
            )
            frequency = st.number_input(
                "Frequency (number of invoices)",
                min_value=1,
                value=4,
                step=1,
                help="Number of unique invoices during the observation period.",
                key="frequency_input",
            )
            total_quantity = st.number_input(
                "Total quantity purchased",
                min_value=1,
                value=50,
                step=1,
                help="Total quantity of items purchased by this customer.",
                key="quantity_input",
            )

    with input_right:
        with st.container(border=True):
            st.markdown("#### 💷 Customer value")
            monetary = st.number_input(
                "Historical monetary value (£)",
                min_value=0.0,
                value=500.0,
                step=25.0,
                help="Total historical spending during the observation period.",
                key="monetary_input",
            )
            tenure = st.number_input(
                "Customer tenure (days)",
                min_value=0,
                value=365,
                step=1,
                help="Days between the first purchase and the snapshot date.",
                key="tenure_input",
            )
            product_diversity = st.number_input(
                "Unique products purchased",
                min_value=1,
                value=15,
                step=1,
                help="Number of distinct stock codes purchased.",
                key="diversity_input",
            )

    average_purchase_value = monetary / frequency if frequency else 0.0

    avg_col, info_col = st.columns([0.38, 0.62])
    with avg_col:
        st.metric(
            "Average historical spend per invoice",
            money(average_purchase_value),
            help="This is an input feature, calculated as historical Monetary value divided by invoice Frequency. It is not the model prediction.",
        )
    with info_col:
        st.info(
            "**Historical feature supplied to the model:** "
            "Monetary value ÷ Frequency. It updates as you edit the customer profile. "
            "The actual model prediction appears separately after you press the button."
        )

    st.markdown("<br>", unsafe_allow_html=True)
    predict_col, reset_col = st.columns([0.72, 0.28])

    with predict_col:
        predict_clicked = st.button(
            "✦  Predict future customer spending",
            type="primary",
            use_container_width=True,
        )
    with reset_col:
        reset_clicked = st.button("Reset values", use_container_width=True)

    if reset_clicked:
        for key in [
            "recency_input",
            "frequency_input",
            "quantity_input",
            "monetary_input",
            "tenure_input",
            "diversity_input",
        ]:
            st.session_state.pop(key, None)
        st.rerun()

    if predict_clicked:
        validation_errors = []

        if recency > tenure:
            validation_errors.append(
                "Recency cannot exceed tenure for the observation-period definitions used in this project."
            )
        if product_diversity > total_quantity:
            validation_errors.append(
                "Unique products purchased cannot exceed total quantity purchased."
            )
        if monetary <= 0:
            validation_errors.append(
                "Historical monetary value must be greater than zero for a customer with at least one invoice."
            )

        if validation_errors:
            for message in validation_errors:
                st.error(message)
        else:
            customer_features = {
                "Recency": recency,
                "Frequency": frequency,
                "Monetary": monetary,
                "Tenure": tenure,
                "TotalQuantity": total_quantity,
                "ProductDiversity": product_diversity,
                "AveragePurchaseValue": average_purchase_value,
            }

            input_df = pd.DataFrame(
                [[customer_features[feature] for feature in feature_names]],
                columns=feature_names,
            )

            try:
                raw_prediction = float(model.predict(input_df)[0])
                prediction = max(0.0, raw_prediction)

                st.markdown(
                    f"""
                    <div class="result-card">
                        <div class="result-label">PREDICTED FUTURE SPENDING · 01 AUG – 24 OCT 2011</div>
                        <div class="result-number">{money(prediction)}</div>
                        <div class="result-foot">
                            This is the Random Forest prediction of total spending in the future target period,
                            not the historical average purchase value shown above.
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

                if raw_prediction < 0:
                    st.caption(
                        "The raw model output was negative and is displayed as £0.00, "
                        "since negative future spending is not meaningful."
                    )

                profile_tab, detail_tab = st.tabs(["Customer summary", "Model input features"])

                with profile_tab:
                    p1, p2, p3 = st.columns(3)
                    p1.metric("Purchase frequency", f"{frequency:,} invoices")
                    p2.metric("Recency", f"{recency:,} days")
                    p3.metric("Historical spending", money(monetary))

                    st.caption(
                        "This result is an estimate, not a guaranteed outcome. "
                        "Predictions are most dependable for customer profiles similar "
                        "to the records used to train the model."
                    )

                with detail_tab:
                    st.dataframe(input_df, hide_index=True, use_container_width=True)

            except Exception as exc:
                st.error(f"Prediction could not be generated: {exc}")


# ============================================================
# MODEL INSIGHTS PAGE
# ============================================================
else:
    page_heading(
        "MODEL PERFORMANCE / EVALUATION",
        "Evidence behind the selected model.",
        "Compare all three regression algorithms using the same held-out test set.",
    )

    best_row = MODEL_RESULTS.loc[MODEL_RESULTS["Model"] == "Random Forest"].iloc[0]

    top_metrics = st.columns(3)
    with top_metrics[0]:
        kpi_card("BEST MODEL", "Random Forest", "Selected for deployment")
    with top_metrics[1]:
        kpi_card("LOWEST MAE", money(best_row["MAE"]), "Lower is better")
    with top_metrics[2]:
        kpi_card("HIGHEST R²", f'{best_row["R²"]:.4f}', "Higher is better")

    st.markdown('<div class="section-heading">Model comparison</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="section-caption">Performance values recorded from the notebook evaluation.</div>',
        unsafe_allow_html=True,
    )

    display_results = MODEL_RESULTS.copy()
    display_results["MAE"] = display_results["MAE"].map(money)
    display_results["RMSE"] = display_results["RMSE"].map(money)
    display_results["R²"] = display_results["R²"].map(lambda value: f"{value:.4f}")

    st.dataframe(
        display_results,
        hide_index=True,
        use_container_width=True,
    )

    st.markdown('<div class="section-heading">Performance visualisation</div>', unsafe_allow_html=True)
    chart_one, chart_two = st.columns(2, gap="large")

    with chart_one:
        fig_mae = px.bar(
            MODEL_RESULTS,
            x="Model",
            y="MAE",
            color="Model",
            color_discrete_map=MODEL_COLORS,
            text=MODEL_RESULTS["MAE"].map(lambda value: f"£{value:,.0f}"),
            title="Mean Absolute Error · lower is better",
        )
        fig_mae.update_traces(textposition="outside", cliponaxis=False)
        fig_mae.update_yaxes(title="MAE (£)")
        fig_mae.update_layout(showlegend=False, yaxis_range=[0, 900])
        st.plotly_chart(chart_layout(fig_mae, 365), use_container_width=True)

    with chart_two:
        fig_r2 = px.bar(
            MODEL_RESULTS,
            x="Model",
            y="R²",
            color="Model",
            color_discrete_map=MODEL_COLORS,
            text=MODEL_RESULTS["R²"].map(lambda value: f"{value:.4f}"),
            title="R² Score · higher is better",
        )
        fig_r2.update_traces(textposition="outside", cliponaxis=False)
        fig_r2.update_yaxes(title="R² score")
        fig_r2.update_layout(showlegend=False, yaxis_range=[0, 0.65])
        st.plotly_chart(chart_layout(fig_r2, 365), use_container_width=True)

    fig_rmse = px.bar(
        MODEL_RESULTS,
        x="Model",
        y="RMSE",
        color="Model",
        color_discrete_map=MODEL_COLORS,
        text=MODEL_RESULTS["RMSE"].map(lambda value: f"£{value:,.0f}"),
        title="Root Mean Squared Error · lower is better",
    )
    fig_rmse.update_traces(textposition="outside", cliponaxis=False)
    fig_rmse.update_yaxes(title="RMSE (£)")
    fig_rmse.update_layout(showlegend=False, yaxis_range=[0, 3600])
    st.plotly_chart(chart_layout(fig_rmse, 350), use_container_width=True)

    st.markdown(
        """
        <div class="winner-card">
            <div class="winner-title">✦ Final model: Random Forest Regressor</div>
            <div class="winner-copy">
                Linear Regression, Decision Tree Regressor and Random Forest Regressor
                were evaluated. Random Forest achieved the lowest MAE (£544.97),
                the lowest RMSE (£3,007.20) and the highest R² score (0.5158).
                Based on these test-set metrics, it was selected for the application.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    with st.expander("What do the evaluation metrics mean?"):
        st.markdown(
            """
            - **MAE:** Average absolute difference between actual and predicted spending. Lower is better.
            - **RMSE:** Penalises larger prediction errors more heavily and is expressed in the same currency unit. Lower is better.
            - **R²:** Indicates how much variation in the target is explained by the model on the test set. Higher is better.
            """
        )

    st.caption(
        "These values describe the held-out test set used in the notebook. "
        "They do not guarantee the same performance on new customer populations."
    )


# ============================================================
# FOOTER
# ============================================================
st.markdown(
    """
    <div class="footer">
        CLV Intelligence &nbsp;·&nbsp; Customer Lifetime Value Prediction
        &nbsp;·&nbsp; Predictive Analysis Project
    </div>
    """,
    unsafe_allow_html=True,
)
