import json
import os
import streamlit as st

OUTPUT_DIR = "outputs"


def to_dict(report):
    if hasattr(report, "model_dump"):
        return report.model_dump()
    if isinstance(report, dict):
        return report
    return {}


def safe_list(data, key):
    value = data.get(key, []) if isinstance(data, dict) else []
    return value if isinstance(value, list) else []


def section_heading(title, subtitle=None):
    st.markdown(
        f'<div class="section-heading">{title}</div>',
        unsafe_allow_html=True
    )
    if subtitle:
        st.markdown(
            f'<p class="small-muted">{subtitle}</p>',
            unsafe_allow_html=True
        )


def save_report(filename, report):
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    filepath = os.path.join(OUTPUT_DIR, filename)
    with open(filepath, "w", encoding="utf-8") as file:
        json.dump(
            {"report": to_dict(report)},
            file,
            indent=4,
            ensure_ascii=False
        )


def load_saved_reports():
    file_mapping = {
        "Market Research": "market_research.json",
        "Competitor Analysis": "competitor_analysis.json",
        "Customer Research": "customer_research.json",
        "Business Analysis": "business_analysis.json",
        "Validation Strategy": "validation_strategy.json",
        "Final Report": "final_startup_report.json",
    }

    reports = {}
    for report_name, filename in file_mapping.items():
        filepath = os.path.join(OUTPUT_DIR, filename)
        if not os.path.exists(filepath):
            raise FileNotFoundError(f"Missing report: {filepath}")

        with open(filepath, "r", encoding="utf-8") as file:
            data = json.load(file)

        if isinstance(data, dict) and "report" in data:
            data = data["report"]

        if not isinstance(data, dict):
            raise ValueError(f"{filepath} does not contain a JSON object.")

        reports[report_name] = data

    return reports


def download_json(data, filename, label):
    st.download_button(
        label=label,
        data=json.dumps(data, indent=4, ensure_ascii=False),
        file_name=filename,
        mime="application/json"
    )
