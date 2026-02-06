import streamlit as st
from pathlib import Path
import subprocess
import json
import pandas as pd

st.set_page_config(page_title="Data Quality Dashboard", layout="wide")

RAW_DIR = Path("data/raw")
RAW_DIR.mkdir(parents=True, exist_ok=True)

PROCESSED_DIR = Path("data/processed")
PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

NOTEBOOK_IN = "notebooks/data_quality_pipeline.ipynb"
NOTEBOOK_OUT = "notebooks/output_run.ipynb"

LATEST_CSV = PROCESSED_DIR / "latest.csv"
SUMMARY_CSV = PROCESSED_DIR / "data_health_summary.csv"
AI_CSV = PROCESSED_DIR / "ai_summary.csv"
PROFILE_JSON = PROCESSED_DIR / "profile.json"

st.title("📊 Data Quality Dashboard")
st.caption("Upload a CSV → pipeline runs → dashboard updates automatically.")

uploaded = st.file_uploader("Upload a CSV file", type=["csv"])

if uploaded:
    save_path = RAW_DIR / uploaded.name
    save_path.write_bytes(uploaded.getbuffer())
    st.success(f"Uploaded: {save_path.as_posix()}")

    with st.spinner("Running pipeline (notebook)..."):
        subprocess.run([
            "papermill",
            NOTEBOOK_IN,
            NOTEBOOK_OUT,
            "-k", "python3",
            "-p", "RAW_FILE_PATH", str(save_path)
        ], check=False)

    st.success("Pipeline complete ✅")

# ---------- Load outputs if they exist ----------
profile = None
if PROFILE_JSON.exists():
    try:
        profile = json.loads(PROFILE_JSON.read_text())
    except Exception:
        profile = None

summary_df = pd.read_csv(SUMMARY_CSV) if SUMMARY_CSV.exists() else None
latest_df = pd.read_csv(LATEST_CSV) if LATEST_CSV.exists() else None
ai_df = pd.read_csv(AI_CSV) if AI_CSV.exists() else None

# ---------- Show dashboard ----------
if profile:
    ds = profile.get("dataset_summary", {})
    c1, c2, c3, c4, c5 = st.columns(5)

    c1.metric("Rows", ds.get("rows", "-"))
    c2.metric("Columns", ds.get("columns", "-"))
    c3.metric("Missing Cells", ds.get("missing_cells", "-"))
    c4.metric("Duplicate Rows", ds.get("duplicate_rows", "-"))
    c5.metric("Health Score", ds.get("overall_health_score", "-"))

    st.divider()

    # AI Summary
    st.subheader("🤖 AI Summary")
    if ai_df is not None and not ai_df.empty:
        st.write(str(ai_df.loc[0, "text"]))
    else:
        st.info("AI summary not available yet.")

    st.divider()

# Column health table
st.subheader("🧪 Column Health")
if summary_df is not None:
    st.dataframe(summary_df, use_container_width=True)
else:
    st.info("Upload a CSV to generate column health outputs.")

# Charts
if summary_df is not None:
    st.subheader("📈 Missingness by Column")
    miss_chart = summary_df.sort_values("missing_pct", ascending=False)[["column_name", "missing_pct"]]
    st.bar_chart(miss_chart.set_index("column_name"))

    st.subheader("📌 Duplicate Values by Column")
    dup_chart = summary_df.sort_values("duplicate_values", ascending=False)[["column_name", "duplicate_values"]]
    st.bar_chart(dup_chart.set_index("column_name"))

# Preview
st.subheader("🔎 Data Preview (latest.csv)")
if latest_df is not None:
    st.dataframe(latest_df.head(30), use_container_width=True)
else:
    st.info("No data preview available yet.")
