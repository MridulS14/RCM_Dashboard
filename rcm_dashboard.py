# streamlit_app.py
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

# -------------- MOCK DATA GENERATION --------------
np.random.seed(42)
months = pd.date_range("2024-01-01", periods=12, freq="M").strftime("%b-%Y")

def random_series(base, fluct=0.1):
    return np.round(base * (1 + np.random.randn(len(months)) * fluct), 2)

df = pd.DataFrame({
    "Month": months,
    "Appointments_New": random_series(500, 0.15),
    "Appointments_Followup": random_series(300, 0.15),
    "Appointments_Tele": random_series(150, 0.15),
    "Charges": random_series(300000, 0.1),
    "Charges_Goal": 300000,
    "Collections": random_series(250000, 0.12),
    "Collections_Goal": 250000,
    "Claim_Submission_Rate": np.random.uniform(92, 99, len(months)),
    "Coding_TAT": np.random.uniform(1, 5, len(months)),
    "CCR": np.random.uniform(85, 96, len(months)),
    "Matched_GCR": np.random.uniform(90, 100, len(months)),
    "Open_AR_0_30": random_series(50000, 0.2),
    "Open_AR_31_60": random_series(30000, 0.2),
    "Open_AR_61_90": random_series(20000, 0.2),
    "Open_AR_91_120": random_series(15000, 0.2),
    "Open_AR_120p": random_series(10000, 0.2),
    "Clean_Payment_Rate": np.random.uniform(85, 96, len(months)),
    "Adjudication": np.random.uniform(80, 95, len(months)),
    "Patient_Before": random_series(40000, 0.15),
    "Patient_After": random_series(30000, 0.15),
    "Production_Agent1": random_series(500, 0.2),
    "Production_Agent2": random_series(450, 0.2),
    "Touches_per_Claim": np.random.uniform(1, 5, len(months)),
    "Closure_Rate": np.random.uniform(70, 95, len(months)),
    "TAT_days": np.random.randint(0, 60, len(months)*5)  # histogram data
})

st.set_page_config(layout="wide", page_title="RCM Dashboard Mockup")

st.title("📊 RCM Dashboard — Streamlit Mockup")

# -------------- VISUALS --------------

# 1. Appointments
fig1 = go.Figure()
fig1.add_trace(go.Scatter(x=df["Month"], y=df["Appointments_New"], mode='lines+markers', name="New"))
fig1.add_trace(go.Scatter(x=df["Month"], y=df["Appointments_Followup"], mode='lines+markers', name="Follow-up"))
fig1.add_trace(go.Scatter(x=df["Month"], y=df["Appointments_Tele"], mode='lines+markers', name="Telehealth"))
fig1.update_layout(title="Appointments Over Time by Type")
st.plotly_chart(fig1, use_container_width=True)

# 2. Charges
fig2 = go.Figure()
fig2.add_trace(go.Bar(x=df["Month"], y=df["Charges"], name="Charges"))
fig2.add_trace(go.Scatter(x=df["Month"], y=df["Charges_Goal"], name="Goal", mode="lines"))
fig2.update_layout(title="Charges vs Goal")
st.plotly_chart(fig2, use_container_width=True)

# 3. Collections
fig3 = go.Figure()
fig3.add_trace(go.Bar(x=df["Month"], y=df["Collections"], name="Collections"))
fig3.add_trace(go.Scatter(x=df["Month"], y=df["Collections_Goal"], name="Goal", mode="lines"))
fig3.update_layout(title="Collections vs Goal")
st.plotly_chart(fig3, use_container_width=True)

# 4. % to Goal
col1, col2 = st.columns(2)
col1.metric("% to Goal (Charges)", f"{(df['Charges'].iloc[-1] / df['Charges_Goal'].iloc[-1]) * 100:.1f}%")
col2.metric("% to Goal (Payments)", f"{(df['Collections'].iloc[-1] / df['Collections_Goal'].iloc[-1]) * 100:.1f}%")

# 5. Claim Submission Rate
fig4 = px.line(df, x="Month", y="Claim_Submission_Rate", title="Claim Submission Rate %")
fig4.add_hline(y=98, line_dash="dash", annotation_text="Target 98%")
st.plotly_chart(fig4, use_container_width=True)

# 6. Coding TAT
fig5 = px.box(df, y="Coding_TAT", title="Coding Turnaround Time Distribution")
st.plotly_chart(fig5, use_container_width=True)

# 7. CCR
fig6 = px.line(df, x="Month", y="CCR", title="Clean Claim Rate %")
st.plotly_chart(fig6, use_container_width=True)

# 8. Matched GCR
fig7 = px.line(df, x="Month", y="Matched_GCR", title="Matched GCR %")
st.plotly_chart(fig7, use_container_width=True)

# 9. Open AR
fig8 = go.Figure()
for bucket in ["Open_AR_0_30", "Open_AR_31_60", "Open_AR_61_90", "Open_AR_91_120", "Open_AR_120p"]:
    fig8.add_trace(go.Bar(x=df["Month"], y=df[bucket], name=bucket))
fig8.update_layout(barmode="stack", title="Open AR by Aging Bucket")
st.plotly_chart(fig8, use_container_width=True)

# 10. Clean Payment Rate
fig9 = px.line(df, x="Month", y="Clean_Payment_Rate", title="Clean Payment Rate %")
st.plotly_chart(fig9, use_container_width=True)

# 11. Adjudication
fig10 = px.line(df, x="Month", y="Adjudication", title="Adjudication Rate %")
st.plotly_chart(fig10, use_container_width=True)

# 12. Patient Collections
fig11 = go.Figure()
fig11.add_trace(go.Bar(x=df["Month"], y=df["Patient_Before"], name="Before DOS"))
fig11.add_trace(go.Bar(x=df["Month"], y=df["Patient_After"], name="After DOS"))
fig11.update_layout(barmode="stack", title="Patient Collections Before vs After DOS")
st.plotly_chart(fig11, use_container_width=True)

# 13. Production
fig12 = go.Figure()
fig12.add_trace(go.Bar(x=df["Month"], y=df["Production_Agent1"], name="Agent 1"))
fig12.add_trace(go.Bar(x=df["Month"], y=df["Production_Agent2"], name="Agent 2"))
fig12.update_layout(barmode="group", title="Production by Agent")
st.plotly_chart(fig12, use_container_width=True)

# 14. AR Efficiency
fig13 = px.scatter(df, x="Touches_per_Claim", y="Closure_Rate", text="Month", trendline="ols",
                   title="AR Efficiency — Touches vs Closure %")
st.plotly_chart(fig13, use_container_width=True)

# 15. TAT Histogram
fig14 = px.histogram(df, x="TAT_days", nbins=10, title="TAT Distribution (Days from DOS to Worked Date)")
st.plotly_chart(fig14, use_container_width=True)
