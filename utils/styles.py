"""
Styling utilities for the Road Accident Analytics Portal.
Provides a single source of custom CSS used across all pages.
"""
import streamlit as st

# Primary brand palette
PRIMARY = "#2563EB"
PRIMARY_LIGHT = "#3B82F6"
PRIMARY_VERY_LIGHT = "#EFF6FF"
ACCENT = "#0EA5E9"
SUCCESS = "#16A34A"
WARNING = "#F59E0B"
DANGER = "#DC2626"
DARK = "#0F172A"
GRAY = "#64748B"
LIGHT_BG = "#F8FAFC"
WHITE = "#FFFFFF"
BORDER = "#E2E8F0"

# Severity colors
SEVERITY_COLORS = {
    "Fatal": DANGER,
    "Serious": WARNING,
    "Slight": SUCCESS,
}

# Bright, colorful palette for charts
CHART_PALETTE = [
    "#2563EB", "#0EA5E9", "#16A34A", "#F59E0B",
    "#DC2626", "#8B5CF6", "#EC4899", "#14B8A6",
    "#F97316", "#6366F1",
]


def inject_custom_css():
    """Inject global custom CSS to give the app a premium analytics look."""
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

        :root {
            --primary: #2563EB;
            --primary-light: #3B82F6;
            --primary-very-light: #EFF6FF;
            --accent: #0EA5E9;
            --success: #16A34A;
            --warning: #F59E0B;
            --danger: #DC2626;
            --dark: #0F172A;
            --gray: #64748B;
            --light-bg: #F8FAFC;
            --white: #FFFFFF;
            --border: #E2E8F0;
        }

        html, body, [class*="css"] {
            font-family: 'Inter', -apple-system, sans-serif;
        }

/* ---------- Main app background ---------- */
        .stApp {
            background-color: var(--light-bg);
        }

        /* Reduce top spacing above page headers */
        .block-container {
            padding-top: 1.2rem;
            padding-bottom: 2rem;
        }

        /* ---------- Hide default streamlit header/menu ---------- */
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        header[data-testid="stHeader"] {visibility: hidden;}

        section[data-testid="stSidebar"] {
            background: linear-gradient(180deg, #0F172A 0%, #1E293B 100%);
            border-right: 1px solid rgba(255,255,255,0.06);
            padding-top: 1rem;
        }

        section[data-testid="stSidebar"] * {
            color: #CBD5E1 !important;
        }

        /* ---------- Sidebar brand ---------- */
        .sidebar-brand {
            padding: 0.5rem 0.25rem 1.25rem 0.25rem;
            margin-bottom: 0.5rem;
            text-align: center;
        }
        .brand-mark {
            background: linear-gradient(135deg, #2563EB, #0EA5E9);
            width: 52px; height: 52px;
            border-radius: 14px;
            display: flex; align-items: center; justify-content: center;
            font-size: 1.6rem;
            margin: 0 auto 0.6rem auto;
            box-shadow: 0 8px 20px rgba(37,99,235,0.35);
        }
        .brand-title {
            font-size: 1.3rem; font-weight: 800; color: #FFFFFF !important;
            letter-spacing: -0.5px;
        }
        .brand-sub {
            font-size: 0.72rem; color: #94A3B8 !important; font-weight: 500;
            letter-spacing: 0.5px;
        }
        .sidebar-divider {
            border-top: 1px solid rgba(255,255,255,0.08);
            margin: 0.75rem 0;
        }
        .sidebar-label {
            font-size: 0.66rem; font-weight: 700; letter-spacing: 1.5px;
            color: #64748B !important; margin-bottom: 0.4rem;
        }

/* ---------- Sidebar navigation (no bullets, clean buttons) ---------- */
        div[role="radiogroup"] label {
            background: transparent;
            border-radius: 10px;
            padding: 0.6rem 0.9rem;
            margin-bottom: 0.2rem;
            transition: all 0.15s ease;
            border: 1px solid transparent;
            font-size: 0.92rem;
            list-style: none;
        }
/* Hide the radio bullet circle (robust, version-agnostic selector) */
        div[role="radiogroup"] label > div:first-child,
        div[role="radiogroup"] label > div:first-of-type,
        div[role="radiogroup"] label [data-testid="stRadio"] > div > div:first-child,
        div[role="radiogroup"] label [data-testid="stRadio"] > div label span:first-child,
        div[role="radiogroup"] label > span:first-child {
            display: none !important;
        }
        /* Hide any pseudo-element bullets */
        div[role="radiogroup"] label::before,
        div[role="radiogroup"] label::after {
            content: none !important;
        }
        div[role="radiogroup"] label:hover {
            background: rgba(37,99,235,0.12);
        }
        div[role="radiogroup"] label:has(input:checked) {
            background: linear-gradient(135deg, rgba(37,99,235,0.35), rgba(14,165,233,0.25));
            border-color: rgba(37,99,235,0.5);
            color: #FFFFFF !important;
        }
div[role="radiogroup"] label:has(input:checked) p {
            color: #FFFFFF !important;
            font-weight: 600;
        }

        /* ---------- Sidebar navigation buttons ---------- */
        section[data-testid="stSidebar"] .stButton > button {
            background: transparent;
            color: #CBD5E1 !important;
            border: 1px solid transparent;
            border-radius: 10px;
            padding: 0.6rem 0.9rem;
            font-size: 0.92rem;
            font-weight: 500;
            text-align: left;
            box-shadow: none !important;
            transition: all 0.15s ease;
        }
        section[data-testid="stSidebar"] .stButton > button:hover {
            background: rgba(37,99,235,0.12);
            color: #FFFFFF !important;
            box-shadow: none !important;
        }
        section[data-testid="stSidebar"] .stButton > button[kind="primary"] {
            background: linear-gradient(135deg, rgba(37,99,235,0.45), rgba(14,165,233,0.3));
            border-color: rgba(37,99,235,0.5);
            color: #FFFFFF !important;
            font-weight: 600;
        }
        section[data-testid="stSidebar"] .stButton > button[kind="primary"]:hover {
            background: linear-gradient(135deg, rgba(37,99,235,0.55), rgba(14,165,233,0.4));
        }

        /* ---------- Sidebar expander ---------- */
        section[data-testid="stSidebar"] details[data-testid="stExpander"] {
            background: rgba(255,255,255,0.04);
            border: 1px solid rgba(255,255,255,0.08);
            border-radius: 12px;
        }
        section[data-testid="stSidebar"] details[data-testid="stExpander"] summary {
            color: #E2E8F0 !important; font-weight: 600;
        }

        /* ---------- Sidebar stats/footer ---------- */
        .sidebar-stats {
            background: rgba(255,255,255,0.04);
            border-radius: 12px;
            padding: 0.9rem 1rem;
        }
        .stat-row {
            display: flex; justify-content: space-between;
            padding: 0.25rem 0; font-size: 0.82rem;
        }
        .stat-row span { color: #94A3B8 !important; }
        .stat-row b { font-weight: 700; color: #E2E8F0 !important; }
.stat-row b.fatal { color: #F87171 !important; }
        .stat-row b.serious { color: #FBBF24 !important; }
        .stat-row b.slight { color: #4ADE80 !important; }

        /* ---------- Cards ---------- */
        .card {
            background: var(--white);
            border-radius: 16px;
            padding: 1.4rem 1.5rem;
            box-shadow: 0 1px 3px rgba(15,23,42,0.06), 0 8px 24px rgba(15,23,42,0.05);
            border: 1px solid var(--border);
            margin-bottom: 1rem;
        }

        /* ---------- KPI cards (consistent layout) ---------- */
        .card-kpi {
            background: var(--white);
            border-radius: 16px;
            padding: 1.3rem 1.4rem;
            box-shadow: 0 1px 3px rgba(15,23,42,0.06), 0 8px 24px rgba(15,23,42,0.05);
            border: 1px solid var(--border);
            border-top: 4px solid var(--primary);
            transition: transform 0.15s ease, box-shadow 0.15s ease;
            height: 100%;
            min-height: 150px;
            display: flex;
            flex-direction: column;
            justify-content: space-between;
            margin-bottom: 1rem;
        }
        .card-kpi:hover {
            transform: translateY(-3px);
            box-shadow: 0 12px 30px rgba(37,99,235,0.15);
        }
        .kpi-top {
            display: flex;
            align-items: center;
            justify-content: space-between;
            margin-bottom: 0.6rem;
        }
        .kpi-icon {
            background: var(--primary-very-light);
            width: 42px; height: 42px;
            border-radius: 12px;
            display: flex; align-items: center; justify-content: center;
            font-size: 1.3rem;
        }
        .kpi-label {
            font-size: 0.72rem; font-weight: 600; color: var(--gray);
            text-transform: uppercase; letter-spacing: 0.6px;
        }
        .kpi-value {
            font-size: 1.8rem; font-weight: 800; color: var(--dark);
            line-height: 1.1; margin: 0.2rem 0;
        }
        .kpi-sub {
            font-size: 0.75rem; color: var(--gray);
        }

        /* ---------- Section titles ---------- */
        .section-title {
            font-size: 1.15rem; font-weight: 700; color: var(--dark);
            margin: 1.4rem 0 0.9rem 0;
            display: flex; align-items: center; gap: 0.5rem;
        }
        .section-title .bar {
            width: 4px; height: 18px; background: var(--primary);
            border-radius: 4px; display: inline-block;
        }

        .page-header {
            background: linear-gradient(135deg, #2563EB 0%, #0EA5E9 100%);
            border-radius: 18px;
            padding: 1.8rem 2rem;
            color: white;
            margin-bottom: 1.5rem;
            box-shadow: 0 10px 30px rgba(37,99,235,0.25);
        }
        .page-header h1 {
            color: white; font-size: 1.7rem; font-weight: 800; margin: 0;
        }
        .page-header p {
            color: rgba(255,255,255,0.9); margin: 0.3rem 0 0 0; font-size: 0.95rem;
        }

        /* ---------- Insight cards ---------- */
        .insight-card {
            background: var(--primary-very-light);
            border-left: 4px solid var(--primary);
            border-radius: 10px;
            padding: 0.85rem 1rem;
            margin-bottom: 0.6rem;
            font-size: 0.88rem;
            color: var(--dark);
        }
        .insight-card b { color: var(--primary); }

        /* ---------- Metrics in native streamlit ---------- */
        div[data-testid="stMetric"] {
            background: var(--white);
            border: 1px solid var(--border);
            border-radius: 14px;
            padding: 1rem 1.2rem;
            box-shadow: 0 1px 3px rgba(15,23,42,0.05);
        }
        div[data-testid="stMetricLabel"] { color: var(--gray); font-weight: 600; }
        div[data-testid="stMetricValue"] { color: var(--dark); font-weight: 800; }

        /* ---------- Expanders ---------- */
        details[data-testid="stExpander"] {
            background: var(--white);
            border: 1px solid var(--border);
            border-radius: 14px;
            box-shadow: 0 1px 3px rgba(15,23,42,0.05);
        }

        /* ---------- Tabs ---------- */
        div[data-testid="stTabs"] button {
            border-radius: 8px;
            font-weight: 600;
        }

        /* ---------- Buttons ---------- */
        .stButton > button {
            background: linear-gradient(135deg, #2563EB, #0EA5E9);
            color: white; font-weight: 600;
            border: none; border-radius: 10px;
            padding: 0.6rem 1.4rem;
            box-shadow: 0 4px 12px rgba(37,99,235,0.25);
            transition: all 0.15s ease;
        }
        .stButton > button:hover {
            transform: translateY(-1px);
            box-shadow: 0 8px 20px rgba(37,99,235,0.35);
        }

        /* ---------- Dataframe ---------- */
        div[data-testid="stDataFrame"] {
            border: 1px solid var(--border);
            border-radius: 14px;
            overflow: hidden;
        }

        /* ---------- Progress bars ---------- */
        .prob-bar {
            margin: 0.4rem 0;
        }
        .prob-label {
            display: flex; justify-content: space-between;
            font-size: 0.82rem; font-weight: 600; margin-bottom: 0.2rem;
        }
        .prob-track {
            background: #E2E8F0; border-radius: 8px; height: 10px; overflow: hidden;
        }
        .prob-fill {
            height: 100%; border-radius: 8px; transition: width 0.5s ease;
        }

        /* ---------- Prompt/result boxes ---------- */
        .pred-box {
            background: linear-gradient(135deg, #2563EB, #0EA5E9);
            color: white; border-radius: 16px; padding: 1.6rem; text-align: center;
            box-shadow: 0 10px 30px rgba(37,99,235,0.3);
        }
        .pred-box .small { font-size: 0.85rem; opacity: 0.9; }
        .pred-box .big { font-size: 2rem; font-weight: 800; margin-top: 0.3rem; }
        .pred-box .conf { font-size: 1rem; opacity: 0.95; margin-top: 0.5rem; }

        .info-chip {
            display: inline-block;
            background: var(--primary-very-light);
            color: var(--primary);
            border: 1px solid #BFDBFE;
            border-radius: 20px;
            padding: 0.25rem 0.8rem;
            font-size: 0.75rem; font-weight: 600;
            margin: 0.15rem;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def kpi_card(label, value, sub="", icon="📌", color=PRIMARY, col=None):
    """Render a consistent KPI card. Optionally place into a column."""
    html = f"""
    <div class="card-kpi" style="border-top-color:{color};">
        <div class="kpi-top">
            <div class="kpi-label">{label}</div>
            <div class="kpi-icon" style="background:{color}20; color:{color};">{icon}</div>
        </div>
        <div class="kpi-value">{value}</div>
        <div class="kpi-sub">{sub}</div>
    </div>
    """
    if col is not None:
        col.markdown(html, unsafe_allow_html=True)
    else:
        st.markdown(html, unsafe_allow_html=True)


def section_title(text):
    """Render a section heading with an accent bar."""
    st.markdown(
        f'<div class="section-title"><span class="bar"></span>{text}</div>',
        unsafe_allow_html=True,
    )


def page_header(title, subtitle=""):
    """Render a gradient page header banner."""
    st.markdown(
        f"""
        <div class="page-header">
            <h1>{title}</h1>
            <p>{subtitle}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def insight_card(text):
    """Render an auto-generated insight card."""
    st.markdown(f'<div class="insight-card">{text}</div>', unsafe_allow_html=True)


def probability_bar(label, value, color):
    """Render a custom probability progress bar."""
    pct = round(value * 100.0, 1)
    html = f"""
    <div class="prob-bar">
        <div class="prob-label">
            <span>{label}</span><span>{pct}%</span>
        </div>
        <div class="prob-track">
            <div class="prob-fill" style="width:{pct}%; background:{color};"></div>
        </div>
    </div>
    """
    st.markdown(html, unsafe_allow_html=True)
