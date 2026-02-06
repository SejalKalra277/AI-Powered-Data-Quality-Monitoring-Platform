# Data Quality & AI-Powered Analytics Dashboard

An end-to-end data quality monitoring system that automatically profiles uploaded datasets, generates AI-driven insights, and visualizes results through an interactive dashboard.

This project demonstrates how raw data can be transformed into production-ready analytics using Python, Jupyter, LLMs, and Streamlit.

---

## 🚀 What this project does

- Accepts raw CSV uploads through a web interface
- Runs an automated data quality pipeline using a Jupyter notebook
- Computes column level and dataset level health metrics
- Generates an AI written executive summary using an LLM
- Produces standardized outputs for dashboards and analytics
- Displays results in a live, interactive dashboard

---

## 🧠 Key Features

- **Automated data profiling**  
  Missing values, duplicates, uniqueness, data types, and health scores

- **AI-generated insights**  
  Natural language summary explaining data readiness and cleanup actions

- **Notebook-driven pipeline**  
  Core logic implemented in a reusable Jupyter notebook, executed programmatically

- **Live dashboard**  
  Streamlit-based UI for instant inspection and testing

- **Production-style outputs**  
  Stable files (`latest.csv`, `profile.json`) suitable for BI tools like Tableau

---

## 🏗️ Architecture Overview
 CSV Upload

   ↓
   
Streamlit App

   ↓
   
Papermill (executes Jupyter Notebook)

   ↓
   
Data Quality Pipeline + LLM Summary

   ↓
   
Processed Outputs

   ↓
   
Interactive Dashboard



## ▶️ Run locally

-pip install -r requirements.txt

-streamlit run app.py

## To enable AI-generated summaries, set an OpenAI API key:
export OPENAI_API_KEY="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"



