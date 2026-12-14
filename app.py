import base64
from datetime import datetime
from pathlib import Path
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.ensemble import RandomForestRegressor
from sklearn.cluster import KMeans
from sklearn.metrics import r2_score
from reportlab.pdfgen import canvas

# ------------------ PATHS & PAGE CONFIG ------------------
BASE_DIR = Path(__file__).resolve().parent
ASSETS_DIR = BASE_DIR / "assets"
DATA_PATH = BASE_DIR / "data (1).csv"
REPORT_PATH = BASE_DIR / "study_report.pdf"

st.set_page_config(
    page_title="AI StudyPlanner",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ------------------ ASSET LOADER ------------------
@st.cache_data
def load_svg_data_uri(filename):
    svg_path = ASSETS_DIR / filename
    if not svg_path.exists():
        return ""
    encoded = base64.b64encode(svg_path.read_bytes()).decode("utf-8")
    return f"data:image/svg+xml;base64,{encoded}"


# ------------------ CUSTOM THEME & CSS ------------------
def inject_custom_css():
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

        /* Hide Streamlit Chrome, Toolbar & Sidebar */
        header[data-testid="stHeader"],
        #MainMenu,
        footer,
        section[data-testid="stSidebar"],
        [data-testid="collapsedControl"] {
            display: none !important;
            visibility: hidden !important;
        }

        /* App Base */
        .stApp {
            background-color: #F7F8FC;
            color: #111827;
            font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
        }

        .block-container {
            padding-top: 16px !important;
            padding-bottom: 48px !important;
            padding-left: 48px !important;
            padding-right: 48px !important;
            max-width: 1440px !important;
        }

        h1, h2, h3, h4 {
            color: #111827 !important;
            font-family: 'Plus Jakarta Sans', sans-serif !important;
            font-weight: 700 !important;
            letter-spacing: -0.02em;
        }

        p, li, span, label {
            color: #111827;
            font-family: 'Plus Jakarta Sans', sans-serif;
        }

        /* Horizontal Navbar Container */
        div[data-testid="stVerticalBlock"]:has(> div.nav-marker) {
            background-color: #FFFFFF;
            border: 1px solid #E2E8F0;
            border-radius: 16px;
            padding: 10px 20px;
            margin-bottom: 24px;
            min-height: 72px;
            display: flex;
            justify-content: center;
        }

        div[data-testid="stVerticalBlock"]:has(> div.nav-marker) > div[data-testid="stHorizontalBlock"] {
            align-items: center !important;
            gap: 4px !important;
            flex-wrap: wrap !important;
        }

        .brand-wrap {
            display: flex;
            align-items: center;
            gap: 10px;
            height: 44px;
            white-space: nowrap;
        }

        .brand-name {
            font-size: 16px;
            font-weight: 700;
            color: #111827;
            letter-spacing: -0.01em;
        }

        /* Nav Link Buttons */
        .nav-link-idle .stButton > button {
            background-color: transparent !important;
            color: #64748B !important;
            border: 1px solid transparent !important;
            border-radius: 10px !important;
            padding: 8px 10px !important;
            font-size: 14px !important;
            font-weight: 500 !important;
            box-shadow: none !important;
            min-height: 40px !important;
            height: 40px !important;
            white-space: nowrap !important;
        }

        .nav-link-idle .stButton > button:hover {
            background-color: #F1F5F9 !important;
            color: #111827 !important;
        }

        .nav-link-idle .stButton > button p {
            color: #64748B !important;
            font-weight: 500 !important;
            font-size: 14px !important;
            white-space: nowrap !important;
        }

        .nav-link-active .stButton > button {
            background-color: #F1EBFF !important;
            color: #6344F5 !important;
            border: 1px solid #DDD6FE !important;
            border-radius: 10px !important;
            padding: 8px 10px !important;
            font-size: 14px !important;
            font-weight: 600 !important;
            box-shadow: none !important;
            min-height: 40px !important;
            height: 40px !important;
            white-space: nowrap !important;
        }

        .nav-link-active .stButton > button p {
            color: #6344F5 !important;
            font-weight: 600 !important;
            font-size: 14px !important;
            white-space: nowrap !important;
        }

        /* Primary Purple CTA Buttons */
        .stButton > button,
        .stDownloadButton > button,
        .stFormSubmitButton > button {
            background-color: #6344F5 !important;
            color: #FFFFFF !important;
            border: 1px solid #6344F5 !important;
            border-radius: 12px !important;
            padding: 10px 20px !important;
            font-size: 15px !important;
            font-weight: 600 !important;
            min-height: 46px !important;
            box-shadow: 0 2px 6px rgba(99, 68, 245, 0.16) !important;
            transition: background-color 0.15s ease, transform 0.15s ease !important;
        }

        .stButton > button:hover,
        .stDownloadButton > button:hover,
        .stFormSubmitButton > button:hover {
            background-color: #5335D9 !important;
            border-color: #5335D9 !important;
        }

        .stButton > button p,
        .stDownloadButton > button p,
        .stFormSubmitButton > button p {
            color: #FFFFFF !important;
            font-weight: 600 !important;
        }

        /* Outline Purple Button */
        .btn-outline .stButton > button {
            background-color: #FFFFFF !important;
            color: #6344F5 !important;
            border: 1.5px solid #6344F5 !important;
            box-shadow: none !important;
        }

        .btn-outline .stButton > button:hover {
            background-color: #F1EBFF !important;
        }

        .btn-outline .stButton > button p {
            color: #6344F5 !important;
        }

        /* Subtle Feature Link Button inside Feature Cards */
        .btn-soft .stButton > button {
            background-color: #FFFFFF !important;
            color: #111827 !important;
            border: 1px solid #E2E8F0 !important;
            box-shadow: none !important;
            min-height: 40px !important;
            font-size: 14px !important;
        }

        .btn-soft .stButton > button:hover {
            background-color: #F8FAFC !important;
            border-color: #CBD5E1 !important;
        }

        .btn-soft .stButton > button p {
            color: #111827 !important;
            font-size: 14px !important;
        }

        /* Hero Wrapper Styling (No empty box above) */
        div[data-testid="stVerticalBlock"]:has(> div.hero-marker) {
            background: linear-gradient(120deg, #F1EBFF 0%, #EAF4FF 55%, #F7F8FC 100%);
            border: 1px solid #E2E8F0;
            border-radius: 16px;
            padding: 36px 32px;
            margin-bottom: 40px;
        }

        div[data-testid="stVerticalBlock"]:has(> div.hero-marker) > div[data-testid="stHorizontalBlock"] {
            align-items: center !important;
        }

        .hero-label {
            display: inline-block;
            background-color: #FFFFFF;
            border: 1px solid #E2E8F0;
            color: #6344F5;
            font-size: 13px;
            font-weight: 600;
            padding: 6px 14px;
            border-radius: 999px;
            margin-bottom: 16px;
        }

        .hero-heading {
            font-size: 46px;
            font-weight: 800;
            color: #111827;
            line-height: 1.14;
            margin: 0 0 16px 0;
            letter-spacing: -0.025em;
        }

        .hero-highlight {
            color: #6344F5;
        }

        .hero-sub {
            font-size: 16px;
            color: #475569;
            line-height: 1.65;
            margin: 0 0 22px 0;
        }

        .hero-illu-wrap {
            display: flex;
            align-items: center;
            justify-content: center;
            padding: 4px;
        }

        .hero-illu-wrap img {
            width: 100%;
            max-width: 340px;
            height: auto;
            display: block;
        }

        .insights-card {
            background-color: #FFFFFF;
            border: 1px solid #E2E8F0;
            border-radius: 16px;
            padding: 24px;
            box-shadow: 0 4px 16px rgba(17, 24, 39, 0.04);
        }

        .insights-card img {
            width: 100%;
            max-width: 210px;
            height: auto;
            display: block;
            margin: 0 auto 14px auto;
        }

        /* Section Headings */
        .sec-heading {
            font-size: 26px;
            font-weight: 700;
            color: #111827;
            margin: 8px 0 6px 0;
        }

        .sec-sub {
            font-size: 15px;
            color: #64748B;
            margin: 0 0 22px 0;
        }

        /* Page Headings */
        .page-head {
            display: flex;
            align-items: flex-start;
            justify-content: space-between;
            flex-wrap: wrap;
            gap: 16px;
            margin-bottom: 24px;
        }

        .page-title {
            font-size: 32px;
            font-weight: 700;
            color: #111827;
            margin: 0 0 4px 0;
        }

        .page-sub {
            font-size: 15px;
            color: #64748B;
            margin: 0;
        }

        .date-chip {
            display: inline-flex;
            align-items: center;
            gap: 8px;
            background-color: #FFFFFF;
            border: 1px solid #E2E8F0;
            border-radius: 10px;
            padding: 8px 14px;
            font-size: 14px;
            font-weight: 500;
            color: #111827;
        }

        /* Feature Cards */
        .feature-card {
            border-radius: 16px;
            padding: 24px;
            border: 1px solid #E2E8F0;
            min-height: 255px;
            display: flex;
            flex-direction: column;
            justify-content: space-between;
            margin-bottom: 12px;
            transition: transform 0.15s ease;
        }

        .feature-card:hover {
            transform: translateY(-2px);
        }

        .feature-illu {
            margin: 12px 0 4px 0;
            text-align: center;
        }

        .feature-illu img {
            width: 148px;
            height: 88px;
            object-fit: contain;
        }

        /* Standard White & Pastel Cards */
        .ed-card {
            background-color: #FFFFFF;
            border: 1px solid #E2E8F0;
            border-radius: 16px;
            padding: 24px;
            margin-bottom: 20px;
        }

        .ed-card-title {
            font-size: 18px;
            font-weight: 600;
            color: #111827;
            margin: 0 0 8px 0;
            display: flex;
            align-items: center;
            gap: 8px;
        }

        .ed-card-text {
            font-size: 15px;
            color: #64748B;
            line-height: 1.55;
            margin: 0;
        }

        .bg-soft-blue { background-color: #EAF4FF; }
        .bg-soft-peach { background-color: #FFF1E5; }
        .bg-soft-mint { background-color: #E6F8F1; }
        .bg-soft-pink { background-color: #FCEAF4; }
        .bg-soft-lavender { background-color: #F1EBFF; }
        .bg-soft-yellow { background-color: #FFFBEB; }

        /* Metric Overview Cards */
        .metric-card {
            border-radius: 16px;
            padding: 20px;
            border: 1px solid #E2E8F0;
            display: flex;
            align-items: center;
            gap: 16px;
            min-height: 104px;
            margin-bottom: 20px;
        }

        .metric-icon-box {
            width: 46px;
            height: 46px;
            border-radius: 12px;
            display: flex;
            align-items: center;
            justify-content: center;
            background-color: #FFFFFF;
            border: 1px solid #E2E8F0;
            flex-shrink: 0;
        }

        .metric-label {
            font-size: 13px;
            font-weight: 500;
            color: #64748B;
            margin-bottom: 4px;
        }

        .metric-value {
            font-size: 24px;
            font-weight: 700;
            color: #111827;
            line-height: 1.15;
        }

        /* How It Works Step Card */
        .step-card {
            background-color: #FFFFFF;
            border: 1px solid #E2E8F0;
            border-radius: 16px;
            padding: 22px;
            height: 100%;
            position: relative;
        }

        .step-badge {
            width: 32px;
            height: 32px;
            border-radius: 10px;
            display: inline-flex;
            align-items: center;
            justify-content: center;
            font-size: 14px;
            font-weight: 700;
            margin-bottom: 12px;
        }

        .step-connector {
            display: flex;
            align-items: center;
            justify-content: center;
            height: 100%;
            color: #94A3B8;
            font-size: 18px;
        }

        /* Timetable Rows */
        .plan-row {
            display: flex;
            align-items: center;
            justify-content: space-between;
            padding: 12px 14px;
            border-radius: 12px;
            border: 1px solid #E2E8F0;
            background-color: #FFFFFF;
            margin-bottom: 10px;
        }

        .plan-row-left {
            display: flex;
            align-items: center;
            gap: 10px;
            font-size: 14px;
            font-weight: 600;
            color: #111827;
        }

        .plan-dot {
            width: 10px;
            height: 10px;
            border-radius: 999px;
            flex-shrink: 0;
        }

        .plan-time {
            font-size: 13px;
            font-weight: 500;
            color: #64748B;
        }

        .field-hint {
            font-size: 13px;
            color: #64748B;
            margin-top: -2px;
            margin-bottom: 6px;
        }

        /* Footer */
        .site-footer {
            background-color: #FFFFFF;
            border: 1px solid #E2E8F0;
            border-radius: 16px;
            padding: 28px 32px;
            margin-top: 48px;
        }

        .footer-grid {
            display: flex;
            justify-content: space-between;
            align-items: flex-start;
            flex-wrap: wrap;
            gap: 24px;
        }

        .footer-bottom {
            border-top: 1px solid #E2E8F0;
            margin-top: 20px;
            padding-top: 16px;
            display: flex;
            justify-content: space-between;
            flex-wrap: wrap;
            gap: 12px;
            font-size: 13px;
            color: #64748B;
        }

        @media (max-width: 960px) {
            .block-container {
                padding-left: 16px !important;
                padding-right: 16px !important;
            }
            .hero-heading {
                font-size: 34px;
            }
            div[data-testid="stVerticalBlock"]:has(> div.hero-marker) {
                padding: 24px 18px;
            }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


inject_custom_css()

# ------------------ CACHE & ML BACKEND (PRESERVED) ------------------
@st.cache_data
def load_data():
    df = pd.read_csv(DATA_PATH)
    df.columns = df.columns.str.strip().str.lower()
    if "name" in df.columns:
        df = df.drop(columns=["name"])
    return df.dropna()


@st.cache_resource
def train_model(df):
    X = df[[
        "sleep_hours",
        "focus_level",
        "stress_level",
        "screen_time",
        "physical_activity",
        "attendance",
        "previous_marks",
    ]]

    y = df["performance"]

    model = RandomForestRegressor(n_estimators=50)
    model.fit(X, y)
    return model


@st.cache_resource
def train_clustering(df):
    kmeans = KMeans(n_clusters=3, random_state=42)
    kmeans.fit(df[["study_hours", "performance"]])
    return kmeans


try:
    df = load_data()
    model = train_model(df)
    kmeans = train_clustering(df)
    MODEL_LOAD_ERROR = None
except Exception as exc:
    df = None
    model = None
    kmeans = None
    MODEL_LOAD_ERROR = str(exc)


# ------------------ PDF FUNCTION (PRESERVED) ------------------
def create_pdf(score, category):
    c = canvas.Canvas(str(REPORT_PATH))
    c.drawString(100, 800, "AI Study Planner Report")
    c.drawString(100, 760, f"Predicted Score: {round(score,2)}%")
    c.drawString(100, 720, f"Category: {category}")
    c.drawString(100, 680, "Follow the recommended timetable!")
    c.save()


# ------------------ AI RESPONSE FUNCTION (PRESERVED) ------------------
def get_ai_response(text):
    text = text.lower()

    if "focus" in text:
        return "Try Pomodoro technique (25 min study + 5 min break)"
    elif "stress" in text:
        return "Take breaks, meditate, and stay calm"
    elif "time" in text:
        return "Make a daily timetable and follow it consistently"
    elif "marks" in text:
        return "Practice previous papers and revise regularly"
    else:
        return "Stay consistent, revise daily, and avoid distractions"


# ------------------ NAVIGATION & SESSION STATE ------------------
NAV_ITEMS = [
    "Home",
    "Dashboard",
    "Assessment",
    "AI Prediction",
    "Study Planner",
    "Analytics",
    "Recommendations",
    "Reports",
    "About",
]

if "nav_page" not in st.session_state:
    st.session_state.nav_page = "Home"

# Preserve exact existing slider defaults
DEFAULT_INPUTS = {
    "sleep": 7,
    "focus": 5,
    "stress": 5,
    "screen": 3,
    "physical": 1,
    "attendance": 80,
    "previous": 70,
}
for k, v in DEFAULT_INPUTS.items():
    if k not in st.session_state:
        st.session_state[k] = v

if "plan_generated" not in st.session_state:
    st.session_state.plan_generated = False


def navigate_to(page_name):
    st.session_state.nav_page = page_name
    st.rerun()


def validate_inputs(sleep, focus, stress, screen, physical, attendance, previous):
    checks = [
        (4 <= sleep <= 10, "Sleep Hours must be between 4 and 10."),
        (1 <= focus <= 10, "Focus Level must be between 1 and 10."),
        (1 <= stress <= 10, "Stress Level must be between 1 and 10."),
        (0 <= screen <= 10, "Screen Time must be between 0 and 10."),
        (0 <= physical <= 5, "Physical Activity must be between 0 and 5."),
        (50 <= attendance <= 100, "Attendance must be between 50 and 100."),
        (0 <= previous <= 100, "Previous Marks must be between 0 and 100."),
    ]
    return [msg for ok, msg in checks if not ok]


def run_prediction_pipeline():
    """Executes the exact existing ML prediction, clustering, accuracy, and PDF generation."""
    if MODEL_LOAD_ERROR is not None or model is None or kmeans is None or df is None:
        raise RuntimeError(f"Model or dataset is unavailable: {MODEL_LOAD_ERROR}")

    sleep = st.session_state.sleep
    focus = st.session_state.focus
    stress = st.session_state.stress
    screen = st.session_state.screen
    physical = st.session_state.physical
    attendance = st.session_state.attendance
    previous = st.session_state.previous

    user_data = [[sleep, focus, stress, screen, physical, attendance, previous]]
    predicted_score = model.predict(user_data)[0]

    if predicted_score > 85:
        category = "🏆 Top Performer"
    elif predicted_score > 60:
        category = "⚖️ Average Student"
    else:
        category = "⚠️ Needs Improvement"

    cluster_result = kmeans.predict([[sleep, predicted_score]])[0]

    y_pred = model.predict(df[[
        "sleep_hours",
        "focus_level",
        "stress_level",
        "screen_time",
        "physical_activity",
        "attendance",
        "previous_marks",
    ]])

    accuracy = r2_score(df["performance"], y_pred)

    create_pdf(predicted_score, category)

    st.session_state.predicted_score = predicted_score
    st.session_state.category = category
    st.session_state.cluster_result = cluster_result
    st.session_state.accuracy = accuracy
    st.session_state.plan_generated = True


def clean_label(text):
    for prefix in ["🏆 ", "⚖️ ", "⚠️ ", "📘 "]:
        if text.startswith(prefix):
            return text[len(prefix):]
    return text


def get_study_plan_details(predicted_score):
    if predicted_score < 60:
        return {
            "hours_label": "2–3 hrs/day",
            "plan_name": "2–3 Hours Plan",
            "slots": [
                ("Basics Study", "Session 1", "#10B981", "Review foundational concepts and class notes step by step."),
                ("Practice", "Session 2", "#F59E0B", "Solve guided examples and foundational exercises."),
                ("Revision", "Session 3", "#6344F5", "Recap key formulas and summary points."),
            ],
        }
    elif predicted_score < 85:
        return {
            "hours_label": "4–5 hrs/day",
            "plan_name": "4–5 Hours Plan",
            "slots": [
                ("Core Subjects", "Session 1", "#10B981", "Focus on main subjects and priority chapters."),
                ("Practice", "Session 2", "#F59E0B", "Work through sample questions and timed sets."),
                ("Revision", "Session 3", "#6344F5", "Consolidate lessons using active recall."),
            ],
        }
    else:
        return {
            "hours_label": "6+ hrs/day",
            "plan_name": "6+ Hours Plan",
            "slots": [
                ("Deep Study", "Session 1", "#10B981", "Tackle advanced concepts with uninterrupted focus."),
                ("Practice", "Session 2", "#F59E0B", "Attempt full-length mock tests and past papers."),
                ("Revision", "Session 3", "#6344F5", "Refine weak areas and review high-yield notes."),
            ],
        }


def get_active_recommendations():
    focus = st.session_state.focus
    stress = st.session_state.stress
    screen = st.session_state.screen
    physical = st.session_state.physical
    predicted_score = st.session_state.predicted_score

    recs = []
    if focus < 5:
        recs.append((
            "bg-soft-lavender",
            "#6344F5",
            "Improve Focus",
            "Improve focus using Pomodoro Technique",
            "Studying in 25-minute focused intervals with 5-minute breaks reduces fatigue and improves retention.",
        ))
    if stress > 7:
        recs.append((
            "bg-soft-peach",
            "#F59E0B",
            "Manage Stress",
            "Reduce stress with meditation",
            "Short breathing exercises and scheduled breaks lower cognitive overload and help you stay calm.",
        ))
    if screen > 6:
        recs.append((
            "bg-soft-pink",
            "#EC4899",
            "Reduce Screen Time",
            "Reduce screen time",
            "Limiting non-study screen exposure protects your attention span and supports better sleep.",
        ))
    if physical < 1:
        recs.append((
            "bg-soft-blue",
            "#38BDF8",
            "Increase Physical Activity",
            "Increase physical activity",
            "Daily movement improves energy, mood, and memory consolidation between study blocks.",
        ))
    if predicted_score > 85:
        recs.append((
            "bg-soft-mint",
            "#10B981",
            "Strong Performance",
            "You're performing excellently!",
            "Your current routine aligns with top-performing habits. Maintain consistency with mock tests.",
        ))
    return recs


# ------------------ SVG OUTLINE ICON HELPERS ------------------
def svg_icon(name, color="#6344F5", size=20):
    icons = {
        "cap": f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 10v6M2 10l10-5 10 5-10 5z"/><path d="M6 12v5c3 3 9 3 12 0v-5"/></svg>',
        "clock": f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/></svg>',
        "target": f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="2"/></svg>',
        "chart": f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><line x1="18" y1="20" x2="18" y2="10"/><line x1="12" y1="20" x2="12" y2="4"/><line x1="6" y1="20" x2="6" y2="14"/></svg>',
        "calendar": f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4" width="18" height="18" rx="2"/><line x1="16" y1="2" x2="16" y2="6"/><line x1="8" y1="2" x2="8" y2="6"/><line x1="3" y1="10" x2="21" y2="10"/></svg>',
        "sparkles": f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3l1.9 5.8L20 11l-6.1 2.2L12 19l-1.9-5.8L4 11l6.1-2.2z"/></svg>',
        "book": f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"/><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"/></svg>',
        "file": f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/></svg>',
    }
    return icons.get(name, icons["cap"])


def render_top_navbar():
    with st.container():
        st.markdown('<div class="nav-marker"></div>', unsafe_allow_html=True)
        # Proportional column widths so no label wraps or clips
        col_weights = [2.1, 0.85, 1.1, 1.15, 1.3, 1.35, 1.0, 1.65, 0.95, 0.85]
        cols = st.columns(col_weights, gap="small")

        with cols[0]:
            st.markdown(
                f"""
                <div class="brand-wrap">
                    {svg_icon("cap", "#6344F5", 22)}
                    <span class="brand-name">AI StudyPlanner</span>
                </div>
                """,
                unsafe_allow_html=True,
            )

        for col, page_name in zip(cols[1:], NAV_ITEMS):
            with col:
                cls = "nav-link-active" if st.session_state.nav_page == page_name else "nav-link-idle"
                st.markdown(f'<div class="{cls}">', unsafe_allow_html=True)
                if st.button(page_name, key=f"top_nav_{page_name}", use_container_width=True):
                    if st.session_state.nav_page != page_name:
                        navigate_to(page_name)
                st.markdown("</div>", unsafe_allow_html=True)


def render_page_header(title, subtitle, show_date=False):
    date_html = ""
    if show_date:
        today_str = datetime.now().strftime("%a, %d %b %Y")
        date_html = f'<div class="date-chip">{svg_icon("calendar", "#6344F5", 16)}<span>{today_str}</span></div>'

    st.markdown(
        f"""
        <div class="page-head">
            <div>
                <h1 class="page-title">{title}</h1>
                <p class="page-sub">{subtitle}</p>
            </div>
            {date_html}
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_empty_state():
    st.markdown(
        f"""
        <div class="ed-card">
            <div class="ed-card-title">{svg_icon("target", "#6344F5", 20)}<span>No Assessment Completed Yet</span></div>
            <p class="ed-card-text" style="margin-bottom: 12px;">
                Complete the Student Assessment to generate your real AI performance prediction, personalized
                timetable, dataset analytics, recommendations, and downloadable PDF report.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    if st.button("Start Assessment", key="empty_start_assessment"):
        navigate_to("Assessment")


# ------------------ RENDER HEADER ------------------
render_top_navbar()

if MODEL_LOAD_ERROR is not None:
    st.error(f"Dataset or model could not be loaded: {MODEL_LOAD_ERROR}")

# ------------------ PAGE 1: HOME ------------------
if st.session_state.nav_page == "Home":
    hero_student_uri = load_svg_data_uri("hero-student.svg")
    perf_chart_uri = load_svg_data_uri("performance-chart.svg")

    with st.container():
        st.markdown('<div class="hero-marker"></div>', unsafe_allow_html=True)
        h_left, h_mid, h_right = st.columns([1.25, 1.05, 0.95], gap="large")

        with h_left:
            st.markdown(
                """
                <span class="hero-label">AI-Powered Student Companion</span>
                <h1 class="hero-heading">
                    Learn Smarter,<br>Achieve <span class="hero-highlight">Better.</span>
                </h1>
                <p class="hero-sub">
                    Plan your daily study routine with confidence. AI Study Planner analyzes your
                    sleep, focus, stress, screen time, attendance and past scores to predict academic
                    performance and create a personalized study schedule.
                </p>
                """,
                unsafe_allow_html=True,
            )
            btn1, btn2 = st.columns(2, gap="small")
            with btn1:
                if st.button("Get Started →", key="home_get_started", use_container_width=True):
                    navigate_to("Dashboard")
            with btn2:
                st.markdown('<div class="btn-outline">', unsafe_allow_html=True)
                if st.button("Explore Features", key="home_explore", use_container_width=True):
                    navigate_to("About")
                st.markdown("</div>", unsafe_allow_html=True)

        with h_mid:
            st.markdown(
                f"""
                <div class="hero-illu-wrap">
                    <img src="{hero_student_uri}" alt="Student studying at desk with laptop and books" />
                </div>
                """,
                unsafe_allow_html=True,
            )

        with h_right:
            st.markdown(
                f"""
                <div class="insights-card">
                    <img src="{perf_chart_uri}" alt="Performance growth chart" />
                    <div class="ed-card-title" style="justify-content: center; text-align: center;">
                        Personalized Study Insights
                    </div>
                    <p class="ed-card-text" style="text-align: center; font-size: 14px;">
                        Real ML predictions paired with clear daily plans and actionable suggestions.
                    </p>
                </div>
                """,
                unsafe_allow_html=True,
            )

    # Core Platform Features (6 Equal Pastel Cards)
    st.markdown('<h2 class="sec-heading">Core Platform Features</h2>', unsafe_allow_html=True)
    st.markdown('<p class="sec-sub">Everything you need to understand your habits and plan smarter study days.</p>', unsafe_allow_html=True)

    feature_defs = [
        ("bg-soft-blue", "cap", "#38BDF8", "AI Performance Prediction", "Predict your expected academic score using machine learning and daily study habits.", "performance-chart.svg", "AI Prediction"),
        ("bg-soft-peach", "calendar", "#F59E0B", "Personalized Study Planner", "Generate a structured daily study plan based on your academic needs.", "study-calendar.svg", "Study Planner"),
        ("bg-soft-mint", "chart", "#10B981", "Dataset Analytics", "Visualize focus versus performance, student grouping and model accuracy.", "analytics.svg", "Analytics"),
        ("bg-soft-pink", "file", "#EC4899", "Study Reports", "Get a detailed summary of your predicted performance, study plan and recommendations.", "study-report.svg", "Reports"),
        ("bg-soft-lavender", "sparkles", "#6344F5", "Smart Recommendations", "Receive personalized suggestions to improve your study habits and academic performance.", "recommendations.svg", "Recommendations"),
        ("bg-soft-yellow", "book", "#F59E0B", "Student Assessment", "Understand your learning habits through a guided student assessment.", "assessment.svg", "Assessment"),
    ]

    row1 = st.columns(3, gap="medium")
    row2 = st.columns(3, gap="medium")
    for col, (bg_cls, icon_name, color, title, desc, asset_file, target_page) in zip(row1 + row2, feature_defs):
        asset_uri = load_svg_data_uri(asset_file)
        with col:
            st.markdown(
                f"""
                <div class="feature-card {bg_cls}">
                    <div>
                        <div class="ed-card-title">{svg_icon(icon_name, color, 18)}<span>{title}</span></div>
                        <p class="ed-card-text" style="color: #475569; font-size: 14px;">{desc}</p>
                    </div>
                    <div class="feature-illu">
                        <img src="{asset_uri}" alt="{title}" />
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            st.markdown('<div class="btn-soft">', unsafe_allow_html=True)
            if st.button(f"Open {target_page}", key=f"feat_btn_{target_page}", use_container_width=True):
                navigate_to(target_page)
            st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("<div style='height: 28px;'></div>", unsafe_allow_html=True)

    # How It Works (4 Connected Steps)
    st.markdown('<h2 class="sec-heading">How It Works</h2>', unsafe_allow_html=True)
    st.markdown('<p class="sec-sub">Four simple steps from assessment to your personalized study roadmap.</p>', unsafe_allow_html=True)

    step_cols = st.columns([1, 0.14, 1, 0.14, 1, 0.14, 1], gap="small")
    steps_data = [
        ("1", "#EAF4FF", "#38BDF8", "Complete Student Assessment", "Enter your sleep, focus, stress, screen time, activity, attendance and marks."),
        ("2", "#F1EBFF", "#6344F5", "Predict Academic Performance", "Random Forest Regression forecasts your score using real dataset patterns."),
        ("3", "#FFF1E5", "#F59E0B", "Generate Personalized Study Plan", "Receive a 2–3, 4–5, or 6+ hour daily timetable tailored to your profile."),
        ("4", "#E6F8F1", "#10B981", "Receive Recommendations and Reports", "View targeted study tips and download your PDF summary report."),
    ]
    for idx, (num, bg, fg, title, desc) in enumerate(steps_data):
        with step_cols[idx * 2]:
            st.markdown(
                f"""
                <div class="step-card">
                    <div class="step-badge" style="background-color: {bg}; color: {fg};">{num}</div>
                    <div class="ed-card-title" style="font-size: 16px;">{title}</div>
                    <p class="ed-card-text" style="font-size: 14px;">{desc}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )
        if idx < 3:
            with step_cols[idx * 2 + 1]:
                st.markdown('<div class="step-connector">→</div>', unsafe_allow_html=True)

    # Minimal Professional Footer
    st.markdown(
        f"""
        <div class="site-footer">
            <div class="footer-grid">
                <div>
                    <div class="brand-wrap" style="height: auto; margin-bottom: 8px;">
                        {svg_icon("cap", "#6344F5", 20)}
                        <span class="brand-name">AI StudyPlanner</span>
                    </div>
                    <p class="ed-card-text" style="font-size: 14px; max-width: 360px;">
                        A student-friendly AI study planning platform combining Random Forest predictions,
                        KMeans clustering, and structured daily timetables.
                    </p>
                </div>
                <div>
                    <div style="font-size: 14px; font-weight: 600; color: #111827; margin-bottom: 6px;">Quick Navigation</div>
                    <div style="font-size: 13px; color: #64748B; line-height: 1.8;">
                        Home &nbsp;•&nbsp; Dashboard &nbsp;•&nbsp; Assessment &nbsp;•&nbsp; AI Prediction &nbsp;•&nbsp; Study Planner
                    </div>
                </div>
                <div>
                    <div style="font-size: 14px; font-weight: 600; color: #111827; margin-bottom: 6px;">About the Project</div>
                    <div style="font-size: 13px; color: #64748B; line-height: 1.8;">
                        Python &amp; Streamlit &nbsp;•&nbsp; Scikit-Learn &nbsp;•&nbsp; Matplotlib &nbsp;•&nbsp; ReportLab
                    </div>
                </div>
            </div>
            <div class="footer-bottom">
                <span>© {datetime.now().year} AI StudyPlanner. All rights reserved.</span>
                <span>Built for students to learn smarter every day.</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

# ------------------ PAGE 2: DASHBOARD ------------------
elif st.session_state.nav_page == "Dashboard":
    render_page_header(
        "Hello, Student",
        "Your AI-powered study companion to plan, predict, and improve your performance.",
        show_date=True,
    )

    if not st.session_state.plan_generated:
        render_empty_state()
    else:
        predicted_score = st.session_state.predicted_score
        category = clean_label(st.session_state.category)
        plan_info = get_study_plan_details(predicted_score)

        m1, m2, m3, m4 = st.columns(4, gap="medium")
        metrics = [
            (m1, "bg-soft-mint", "cap", "#10B981", "Predicted Score", f"{round(predicted_score, 2)}%"),
            (m2, "bg-soft-peach", "clock", "#F59E0B", "Study Hours", plan_info["hours_label"]),
            (m3, "bg-soft-pink", "target", "#EC4899", "Focus Rate", f"{st.session_state.focus} / 10"),
            (m4, "bg-soft-blue", "chart", "#38BDF8", "Attendance", f"{st.session_state.attendance}%"),
        ]
        for col, bg_cls, icon_name, icon_color, label, val in metrics:
            with col:
                st.markdown(
                    f"""
                    <div class="metric-card {bg_cls}">
                        <div class="metric-icon-box">{svg_icon(icon_name, icon_color, 22)}</div>
                        <div>
                            <div class="metric-label">{label}</div>
                            <div class="metric-value">{val}</div>
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

        g1, g2, g3 = st.columns([1.15, 1.05, 1], gap="medium")

        with g1:
            st.markdown(
                f'<div class="ed-card"><div class="ed-card-title">{svg_icon("chart", "#6344F5", 18)}<span>Performance Comparison</span></div>'
                f'<p class="ed-card-text" style="font-size: 14px; margin-bottom: 10px;">Previous marks vs AI predicted score and dataset average.</p>',
                unsafe_allow_html=True,
            )
            dataset_avg = float(df["performance"].mean())
            fig1, ax1 = plt.subplots(figsize=(4.6, 2.7), dpi=120)
            fig1.patch.set_facecolor("#FFFFFF")
            ax1.set_facecolor("#FFFFFF")
            labels = ["Previous", "Dataset Avg", "Predicted"]
            vals = [st.session_state.previous, round(dataset_avg, 2), round(predicted_score, 2)]
            colors = ["#38BDF8", "#6344F5", "#10B981"]
            bars = ax1.bar(labels, vals, color=colors, width=0.5)
            ax1.set_ylim(0, 110)
            ax1.set_ylabel("Score (%)", color="#64748B", fontsize=9)
            ax1.tick_params(colors="#64748B", labelsize=9)
            ax1.spines["top"].set_visible(False)
            ax1.spines["right"].set_visible(False)
            ax1.spines["left"].set_color("#E2E8F0")
            ax1.spines["bottom"].set_color("#E2E8F0")
            ax1.grid(axis="y", linestyle="--", alpha=0.4, color="#E2E8F0")
            for bar, v in zip(bars, vals):
                ax1.text(bar.get_x() + bar.get_width() / 2, v + 2.5, f"{v}%", ha="center", fontsize=8.5, color="#111827", fontweight="bold")
            fig1.tight_layout()
            st.pyplot(fig1)
            st.markdown("</div>", unsafe_allow_html=True)

        with g2:
            st.markdown(
                f'<div class="ed-card"><div class="ed-card-title">{svg_icon("clock", "#F59E0B", 18)}<span>Daily Habit Balance</span></div>'
                f'<p class="ed-card-text" style="font-size: 14px; margin-bottom: 10px;">Hours distribution from your submitted daily routine.</p>',
                unsafe_allow_html=True,
            )
            habit_vals = [st.session_state.sleep, st.session_state.screen, st.session_state.physical]
            habit_labels = ["Sleep", "Screen", "Activity"]
            habit_colors = ["#6344F5", "#EC4899", "#10B981"]
            fig2, ax2 = plt.subplots(figsize=(4.2, 2.7), dpi=120)
            fig2.patch.set_facecolor("#FFFFFF")
            if sum(habit_vals) > 0:
                ax2.pie(
                    habit_vals,
                    labels=habit_labels,
                    colors=habit_colors,
                    autopct="%1.0f%%",
                    startangle=90,
                    wedgeprops={"width": 0.42, "edgecolor": "#FFFFFF"},
                    textprops={"fontsize": 8.5, "color": "#111827"},
                )
            ax2.axis("equal")
            fig2.tight_layout()
            st.pyplot(fig2)
            st.markdown("</div>", unsafe_allow_html=True)

        with g3:
            rows_html = ""
            for act_title, slot_label, dot_color, _ in plan_info["slots"]:
                rows_html += (
                    f'<div class="plan-row">'
                    f'<div class="plan-row-left"><span class="plan-dot" style="background:{dot_color};"></span><span>{act_title}</span></div>'
                    f'<span class="plan-time">{slot_label}</span>'
                    f"</div>"
                )
            st.markdown(
                f"""
                <div class="ed-card">
                    <div class="ed-card-title">{svg_icon("calendar", "#6344F5", 18)}<span>Today's Study Plan</span></div>
                    <p class="ed-card-text" style="font-size: 14px; margin-bottom: 12px;">Recommended: <strong>{plan_info["plan_name"]}</strong></p>
                    {rows_html}
                </div>
                """,
                unsafe_allow_html=True,
            )
            if st.button("View Full Plan", key="dash_full_plan", use_container_width=True):
                navigate_to("Study Planner")

        b_left, b_right = st.columns([1.05, 1.35], gap="medium")
        with b_left:
            summary_df = pd.DataFrame(
                [
                    {"Metric": "Sleep Hours", "Value": f"{st.session_state.sleep} hrs"},
                    {"Metric": "Focus Level", "Value": f"{st.session_state.focus} / 10"},
                    {"Metric": "Stress Level", "Value": f"{st.session_state.stress} / 10"},
                    {"Metric": "Screen Time", "Value": f"{st.session_state.screen} hrs"},
                    {"Metric": "Physical Activity", "Value": f"{st.session_state.physical} hrs"},
                    {"Metric": "Attendance", "Value": f"{st.session_state.attendance}%"},
                    {"Metric": "Previous Marks", "Value": f"{st.session_state.previous}%"},
                    {"Metric": "Predicted Category", "Value": category},
                ]
            )
            st.markdown(
                f'<div class="ed-card"><div class="ed-card-title">{svg_icon("file", "#6344F5", 18)}<span>Assessment Summary</span></div>',
                unsafe_allow_html=True,
            )
            st.dataframe(summary_df, use_container_width=True, hide_index=True)
            st.markdown("</div>", unsafe_allow_html=True)

        with b_right:
            st.markdown(
                f'<div class="ed-card"><div class="ed-card-title">{svg_icon("sparkles", "#9333EA", 18)}<span>AI Recommendations for You</span></div>',
                unsafe_allow_html=True,
            )
            recs = get_active_recommendations()
            if recs:
                rec_cols = st.columns(min(len(recs), 3), gap="small")
                for col, (bg_cls, color, title, _, why) in zip(rec_cols, recs[:3]):
                    with col:
                        st.markdown(
                            f"""
                            <div class="{bg_cls}" style="border: 1px solid #E2E8F0; border-radius: 12px; padding: 14px; height: 100%;">
                                <div style="font-size: 14px; font-weight: 600; color: #111827; margin-bottom: 6px;">{title}</div>
                                <div style="font-size: 13px; color: #475569; line-height: 1.45;">{why}</div>
                            </div>
                            """,
                            unsafe_allow_html=True,
                        )
            else:
                st.markdown(
                    """
                    <div class="bg-soft-mint" style="border: 1px solid #E2E8F0; border-radius: 12px; padding: 14px;">
                        <div style="font-size: 14px; font-weight: 600; color: #111827; margin-bottom: 4px;">Balanced Study Habits</div>
                        <div style="font-size: 13px; color: #475569;">All habit inputs are within healthy thresholds. Continue following your daily plan.</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
            st.markdown("<div style='height: 12px;'></div>", unsafe_allow_html=True)
            q1, q2, q3 = st.columns(3)
            with q1:
                if st.button("Update Assessment", key="dash_upd", use_container_width=True):
                    navigate_to("Assessment")
            with q2:
                if st.button("Open Analytics", key="dash_ana", use_container_width=True):
                    navigate_to("Analytics")
            with q3:
                if st.button("Download Report", key="dash_rep", use_container_width=True):
                    navigate_to("Reports")
            st.markdown("</div>", unsafe_allow_html=True)

# ------------------ PAGE 3: ASSESSMENT ------------------
elif st.session_state.nav_page == "Assessment":
    render_page_header(
        "Student Assessment",
        "Enter your daily study and lifestyle habits to run the AI performance prediction model.",
    )

    with st.form("student_assessment_form"):
        c_left, c_right = st.columns(2, gap="large")

        with c_left:
            st.markdown(
                f"""
                <div class="ed-card bg-soft-mint" style="padding: 16px 20px; margin-bottom: 14px;">
                    <div class="ed-card-title">{svg_icon("target", "#10B981", 18)}<span>Wellbeing &amp; Lifestyle</span></div>
                    <p class="ed-card-text" style="color: #334155; font-size: 14px;">Sleep, stress management, and daily physical activity.</p>
                </div>
                """,
                unsafe_allow_html=True,
            )
            st.markdown('<div class="field-hint">Average nightly sleep duration (4 to 10 hours).</div>', unsafe_allow_html=True)
            sleep = st.slider("Sleep Hours", 4, 10, st.session_state.sleep)

            st.markdown('<div class="field-hint">Self-assessed academic stress level (1 = low, 10 = high).</div>', unsafe_allow_html=True)
            stress = st.slider("Stress Level", 1, 10, st.session_state.stress)

            st.markdown('<div class="field-hint">Daily exercise, sports, or outdoor movement (0 to 5 hours).</div>', unsafe_allow_html=True)
            physical = st.slider("Physical Activity", 0, 5, st.session_state.physical)

        with c_right:
            st.markdown(
                f"""
                <div class="ed-card bg-soft-blue" style="padding: 16px 20px; margin-bottom: 14px;">
                    <div class="ed-card-title">{svg_icon("book", "#38BDF8", 18)}<span>Study Habits &amp; Academics</span></div>
                    <p class="ed-card-text" style="color: #334155; font-size: 14px;">Concentration, screen habits, attendance, and prior marks.</p>
                </div>
                """,
                unsafe_allow_html=True,
            )
            st.markdown('<div class="field-hint">Ability to stay focused during study sessions (1 to 10).</div>', unsafe_allow_html=True)
            focus = st.slider("Focus Level", 1, 10, st.session_state.focus)

            st.markdown('<div class="field-hint">Daily non-study screen time (0 to 10 hours).</div>', unsafe_allow_html=True)
            screen = st.slider("Screen Time", 0, 10, st.session_state.screen)

            st.markdown('<div class="field-hint">Overall class attendance percentage (50% to 100%).</div>', unsafe_allow_html=True)
            attendance = st.slider("Attendance", 50, 100, st.session_state.attendance)

            st.markdown('<div class="field-hint">Most recent exam or assessment score (0% to 100%).</div>', unsafe_allow_html=True)
            previous = st.slider("Previous Marks", 0, 100, st.session_state.previous)

        submitted = st.form_submit_button("Analyze Performance", use_container_width=True)

    if submitted:
        errors = validate_inputs(sleep, focus, stress, screen, physical, attendance, previous)
        if errors:
            for err in errors:
                st.error(err)
        else:
            st.session_state.sleep = sleep
            st.session_state.focus = focus
            st.session_state.stress = stress
            st.session_state.screen = screen
            st.session_state.physical = physical
            st.session_state.attendance = attendance
            st.session_state.previous = previous
            try:
                run_prediction_pipeline()
                st.success(f"Analysis complete. Predicted Score: {round(st.session_state.predicted_score, 2)}% ({clean_label(st.session_state.category)})")
            except Exception as exc:
                st.error(f"Prediction failed: {exc}")

    if st.session_state.plan_generated:
        n1, n2, n3 = st.columns(3)
        with n1:
            if st.button("View AI Prediction", key="ass_pred", use_container_width=True):
                navigate_to("AI Prediction")
        with n2:
            if st.button("View Study Planner", key="ass_plan", use_container_width=True):
                navigate_to("Study Planner")
        with n3:
            if st.button("View Dashboard", key="ass_dash", use_container_width=True):
                navigate_to("Dashboard")

# ------------------ PAGE 4: AI PREDICTION ------------------
elif st.session_state.nav_page == "AI Prediction":
    render_page_header(
        "AI Performance Prediction",
        "Score forecast and study guidance generated by the Random Forest Regression model.",
    )

    if not st.session_state.plan_generated:
        render_empty_state()
    else:
        predicted_score = st.session_state.predicted_score
        category = st.session_state.category
        clamped = max(0.0, min(100.0, float(round(predicted_score, 2))))
        radius = 56
        circ = 2 * 3.14159265 * radius
        offset = circ * (1 - clamped / 100.0)

        if predicted_score > 85:
            explanation = "Your submitted study habits align with top-performing outcomes above 85%."
            advice_text = "Maintain consistency and practice mock tests"
        elif predicted_score > 60:
            explanation = "Your predicted score falls in the average range (60%–85%), with strong potential to improve."
            advice_text = "Focus on revision and practice"
        else:
            explanation = "Your predicted score is below 60%, indicating that adjusting daily habits can help significantly."
            advice_text = "Increase study hours and reduce distractions"

        c1, c2 = st.columns([1.2, 1], gap="large")
        with c1:
            st.markdown(
                f"""
                <div class="ed-card" style="display: flex; align-items: center; gap: 24px; flex-wrap: wrap;">
                    <svg width="140" height="140" viewBox="0 0 140 140">
                        <circle cx="70" cy="70" r="{radius}" stroke="#F1EBFF" stroke-width="12" fill="none"/>
                        <circle cx="70" cy="70" r="{radius}" stroke="#6344F5" stroke-width="12" fill="none"
                            stroke-linecap="round"
                            stroke-dasharray="{circ:.2f}"
                            stroke-dashoffset="{offset:.2f}"
                            transform="rotate(-90 70 70)"/>
                        <text x="70" y="68" text-anchor="middle" font-size="22" font-weight="700" fill="#111827">
                            {round(predicted_score, 1)}%
                        </text>
                        <text x="70" y="88" text-anchor="middle" font-size="11" font-weight="500" fill="#64748B">
                            Predicted
                        </text>
                    </svg>
                    <div style="flex: 1; min-width: 190px;">
                        <div style="font-size: 13px; font-weight: 600; color: #6344F5; margin-bottom: 4px;">Random Forest Forecast</div>
                        <div style="font-size: 28px; font-weight: 700; color: #111827; margin-bottom: 6px;">{round(predicted_score, 2)}%</div>
                        <div style="font-size: 15px; font-weight: 600; color: #111827; margin-bottom: 6px;">Category: {clean_label(category)}</div>
                        <p class="ed-card-text" style="font-size: 14px;">{explanation}</p>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

        with c2:
            st.markdown(
                f"""
                <div class="ed-card bg-soft-lavender" style="height: 100%;">
                    <div class="ed-card-title">{svg_icon("book", "#6344F5", 18)}<span>Study Guidance</span></div>
                    <p style="font-size: 16px; font-weight: 600; color: #111827; margin: 10px 0 8px 0;">{advice_text}</p>
                    <p class="ed-card-text" style="color: #334155; font-size: 14px;">
                        Based on your Sleep ({st.session_state.sleep}h), Focus ({st.session_state.focus}/10),
                        Attendance ({st.session_state.attendance}%), and Previous Marks ({st.session_state.previous}%).
                    </p>
                </div>
                """,
                unsafe_allow_html=True,
            )

        nav1, nav2, _ = st.columns([1, 1, 2])
        with nav1:
            if st.button("Go to Study Planner", key="pred_to_plan", use_container_width=True):
                navigate_to("Study Planner")
        with nav2:
            if st.button("Go to Recommendations", key="pred_to_rec", use_container_width=True):
                navigate_to("Recommendations")

# ------------------ PAGE 5: STUDY PLANNER ------------------
elif st.session_state.nav_page == "Study Planner":
    render_page_header(
        "Study Planner",
        "Structured daily timetable generated from your AI-predicted performance level.",
    )

    if not st.session_state.plan_generated:
        render_empty_state()
    else:
        plan_info = get_study_plan_details(st.session_state.predicted_score)

        st.markdown(
            f"""
            <div class="ed-card bg-soft-blue" style="padding: 18px 22px;">
                <div class="ed-card-title">{svg_icon("calendar", "#6344F5", 18)}<span>Recommended Schedule: {plan_info["plan_name"]}</span></div>
                <p class="ed-card-text" style="color: #334155; font-size: 14px;">
                    Target commitment: <strong>{plan_info["hours_label"]}</strong> divided into three focused daily activities.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        slot_bgs = ["bg-soft-mint", "bg-soft-peach", "bg-soft-lavender"]
        c1, c2, c3 = st.columns(3, gap="medium")
        for col, bg_cls, (act_title, slot_label, dot_color, desc) in zip([c1, c2, c3], slot_bgs, plan_info["slots"]):
            with col:
                st.markdown(
                    f"""
                    <div class="ed-card {bg_cls}" style="height: 100%;">
                        <div style="font-size: 12px; font-weight: 600; color: {dot_color}; margin-bottom: 6px;">{slot_label}</div>
                        <div class="ed-card-title">{act_title}</div>
                        <p class="ed-card-text" style="color: #334155; font-size: 14px;">{desc}</p>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

        st.markdown("### Weekly Timetable Structure")
        schedule_df = pd.DataFrame(
            [
                {"Day": "Monday – Wednesday", "Session 1": plan_info["slots"][0][0], "Session 2": plan_info["slots"][1][0], "Session 3": plan_info["slots"][2][0]},
                {"Day": "Thursday – Friday", "Session 1": plan_info["slots"][0][0], "Session 2": plan_info["slots"][1][0], "Session 3": plan_info["slots"][2][0]},
                {"Day": "Saturday", "Session 1": plan_info["slots"][1][0], "Session 2": plan_info["slots"][2][0], "Session 3": "Self-Assessment"},
                {"Day": "Sunday", "Session 1": plan_info["slots"][2][0], "Session 2": "Light Review", "Session 3": "Rest"},
            ]
        )
        st.dataframe(schedule_df, use_container_width=True, hide_index=True)

# ------------------ PAGE 6: ANALYTICS ------------------
elif st.session_state.nav_page == "Analytics":
    render_page_header(
        "Analytics & Insights",
        "Dataset relationships, KMeans student grouping, and Random Forest model accuracy.",
    )

    if not st.session_state.plan_generated:
        render_empty_state()
    else:
        predicted_score = st.session_state.predicted_score
        focus = st.session_state.focus
        cluster_result = st.session_state.cluster_result
        accuracy = st.session_state.accuracy

        chart_col, side_col = st.columns([1.45, 1], gap="large")

        with chart_col:
            st.markdown(
                f'<div class="ed-card"><div class="ed-card-title">{svg_icon("chart", "#6344F5", 18)}<span>Focus vs Performance</span></div>'
                f'<p class="ed-card-text" style="font-size: 14px; margin-bottom: 10px;">Your predicted score compared with {len(df):,} dataset records.</p>',
                unsafe_allow_html=True,
            )
            fig, ax = plt.subplots(figsize=(7, 4.2), dpi=120)
            fig.patch.set_facecolor("#FFFFFF")
            ax.set_facecolor("#F7F8FC")

            ax.scatter(
                df["focus_level"],
                df["performance"],
                color="#38BDF8",
                alpha=0.25,
                edgecolors="none",
                label="Dataset Students",
            )
            ax.scatter(
                focus,
                predicted_score,
                color="#EC4899",
                edgecolors="#111827",
                linewidths=1.5,
                s=130,
                zorder=5,
                label="Your Prediction",
            )

            ax.set_title("Focus Level vs Performance Score", color="#111827", fontsize=11, fontweight="bold", pad=10)
            ax.set_xlabel("Focus Level", color="#111827", fontsize=10)
            ax.set_ylabel("Performance", color="#111827", fontsize=10)
            ax.tick_params(colors="#64748B", labelsize=9)
            ax.grid(True, linestyle="--", alpha=0.5, color="#E2E8F0")
            ax.spines["top"].set_visible(False)
            ax.spines["right"].set_visible(False)
            ax.spines["left"].set_color("#E2E8F0")
            ax.spines["bottom"].set_color("#E2E8F0")
            ax.legend(frameon=True, facecolor="#FFFFFF", edgecolor="#E2E8F0", fontsize=9)
            fig.tight_layout()
            st.pyplot(fig)
            st.markdown("</div>", unsafe_allow_html=True)

        with side_col:
            if cluster_result == 0:
                group_text = "Group 1: Average Learner"
                group_desc = "Steady study habits with consistent potential for improvement."
            elif cluster_result == 1:
                group_text = "Group 2: Top Performer"
                group_desc = "High-performing study profile. Maintain balance and mock practice."
            else:
                group_text = "Group 3: Needs Improvement"
                group_desc = "Focus on building a structured routine and minimizing distractions."

            st.markdown(
                f"""
                <div class="ed-card bg-soft-peach">
                    <div class="ed-card-title">{svg_icon("target", "#F59E0B", 18)}<span>Student Group Analysis</span></div>
                    <div style="font-size: 18px; font-weight: 700; color: #111827; margin: 8px 0 4px 0;">{group_text}</div>
                    <p class="ed-card-text" style="color: #334155; font-size: 14px;">{group_desc}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )

            st.markdown(
                f"""
                <div class="ed-card bg-soft-mint">
                    <div class="ed-card-title">{svg_icon("sparkles", "#10B981", 18)}<span>Model Accuracy (R²)</span></div>
                    <div style="font-size: 28px; font-weight: 700; color: #111827; margin: 8px 0 4px 0;">{round(accuracy * 100, 2)}%</div>
                    <p class="ed-card-text" style="color: #334155; font-size: 14px;">Evaluated on the full dataset using Random Forest Regression.</p>
                </div>
                """,
                unsafe_allow_html=True,
            )

# ------------------ PAGE 7: RECOMMENDATIONS ------------------
elif st.session_state.nav_page == "Recommendations":
    render_page_header(
        "Study Recommendations",
        "Personalized improvement suggestions based on your submitted study routine.",
    )

    if not st.session_state.plan_generated:
        render_empty_state()
    else:
        recs = get_active_recommendations()
        if recs:
            for bg_cls, color, title, alert_msg, why in recs:
                st.markdown(
                    f"""
                    <div class="ed-card {bg_cls}">
                        <div class="ed-card-title">{svg_icon("sparkles", color, 18)}<span>{title}</span></div>
                        <p style="font-size: 14px; font-weight: 600; color: #111827; margin: 4px 0 6px 0;">{alert_msg}</p>
                        <p class="ed-card-text" style="color: #334155; font-size: 14px;">{why}</p>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
        else:
            st.markdown(
                f"""
                <div class="ed-card bg-soft-mint">
                    <div class="ed-card-title">{svg_icon("sparkles", "#10B981", 18)}<span>Balanced Study Habits</span></div>
                    <p class="ed-card-text" style="color: #334155; font-size: 14px;">
                        None of the risk thresholds were triggered (Focus ≥ 5, Stress ≤ 7, Screen Time ≤ 6, Physical Activity ≥ 1).
                        Continue following your personalized study timetable.
                    </p>
                </div>
                """,
                unsafe_allow_html=True,
            )

# ------------------ PAGE 8: REPORTS ------------------
elif st.session_state.nav_page == "Reports":
    render_page_header(
        "Study Reports",
        "Preview your latest assessment summary and download your PDF study report.",
    )

    if not st.session_state.plan_generated:
        render_empty_state()
    else:
        predicted_score = st.session_state.predicted_score
        category = st.session_state.category
        create_pdf(predicted_score, category)

        st.markdown(
            f"""
            <div class="ed-card bg-soft-pink">
                <div class="ed-card-title">{svg_icon("file", "#EC4899", 18)}<span>AI Study Planner Report Ready</span></div>
                <p class="ed-card-text" style="color: #334155; font-size: 14px; margin-bottom: 8px;">
                    <strong>Predicted Score:</strong> {round(predicted_score, 2)}% &nbsp;|&nbsp;
                    <strong>Category:</strong> {clean_label(category)} &nbsp;|&nbsp;
                    <strong>Plan:</strong> {get_study_plan_details(predicted_score)["plan_name"]}
                </p>
                <p class="ed-card-text" style="color: #475569; font-size: 14px;">
                    Click below to download your generated PDF report file.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        with open(REPORT_PATH, "rb") as file:
            st.download_button(
                label="Download Your Report",
                data=file,
                file_name="study_report.pdf",
                mime="application/pdf",
            )

# ------------------ PAGE 9: ABOUT ------------------
elif st.session_state.nav_page == "About":
    render_page_header(
        "About AI StudyPlanner",
        "How the machine learning pipeline, clustering, and timetable engine work.",
    )

    a1, a2 = st.columns(2, gap="large")
    with a1:
        st.markdown(
            f"""
            <div class="ed-card" style="height: 100%;">
                <div class="ed-card-title">{svg_icon("cap", "#6344F5", 18)}<span>Machine Learning Models</span></div>
                <p class="ed-card-text" style="font-size: 14px;">
                    <strong>Random Forest Regression</strong> (50 estimators) is trained on 7 student habit
                    features (sleep hours, focus level, stress level, screen time, physical activity, attendance,
                    and previous marks) to predict expected performance.<br><br>
                    <strong>KMeans Clustering</strong> (3 clusters) groups records by study hours and performance
                    to identify learner profiles.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with a2:
        st.markdown(
            f"""
            <div class="ed-card bg-soft-lavender" style="height: 100%;">
                <div class="ed-card-title">{svg_icon("book", "#9333EA", 18)}<span>Timetable, Tips &amp; Reports</span></div>
                <p class="ed-card-text" style="color: #334155; font-size: 14px;">
                    • Automatically assigns a <strong>2–3 Hours</strong>, <strong>4–5 Hours</strong>, or <strong>6+ Hours</strong> study plan.<br>
                    • Evaluates focus, stress, screen time, and physical activity thresholds for recommendations.<br>
                    • Generates downloadable PDF study reports using ReportLab.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("### Quick Study Assistant")
    user_q = st.text_input("Ask a study question", placeholder="Ask about focus, stress, time, or marks...")
    if user_q.strip():
        st.info(get_ai_response(user_q))
