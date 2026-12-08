import streamlit as st


def apply_custom_css():
    st.markdown("""
    <style>
        .main {
            background-color: #f7f9fc;
        }

        .block-container {
            padding-top: 2rem;
            padding-bottom: 3rem;
            max-width: 1400px;
        }

        .hero {
            padding: 28px;
            border-radius: 16px;
            background: linear-gradient(120deg, #172554, #2563eb);
            color: white;
            margin-bottom: 25px;
        }

        .hero h1 {
            color: white;
            font-size: 36px;
            margin-bottom: 8px;
        }

        .hero p {
            color: #dbeafe;
            font-size: 16px;
            margin-bottom: 0;
        }

        .section-heading {
            font-size: 23px;
            font-weight: 700;
            margin-top: 25px;
            margin-bottom: 12px;
            color: #172554;
        }

        .small-muted {
            color: #64748b;
            font-size: 13px;
        }

        div[data-testid="stMetric"] {
            background: white;
            border: 1px solid #e2e8f0;
            padding: 18px;
            border-radius: 12px;
        }

        div[data-testid="stMetricValue"] {
            color: #1d4ed8;
        }

        .verdict {
            padding: 18px;
            border-radius: 12px;
            background: #eff6ff;
            border: 1px solid #bfdbfe;
            margin: 10px 0 20px 0;
        }

        .stTabs [data-baseweb="tab-list"] {
            gap: 10px;
        }

        .stTabs [data-baseweb="tab"] {
            padding: 10px 18px;
        }
    </style>
    """, unsafe_allow_html=True)
