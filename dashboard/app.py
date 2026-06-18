import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import numpy as np

# ==================================================
# PAGE CONFIG
# ==================================================

st.set_page_config(
    page_title="Care Transition Analytics",
    page_icon="🏥",
    layout="wide"
)

# ==================================================
# CUSTOM CSS
# ==================================================

st.markdown("""
<style>

.main{
    background-color:#0f172a;
}

[data-testid="stSidebar"]{
    background-color:#2563EB;
}

.metric-card{
    background:linear-gradient(135deg,#1e293b,#334155);
    padding:20px;
    border-radius:15px;
    color:white;
    text-align:center;
    box-shadow:0px 4px 20px rgba(0,0,0,0.3);
}

.hero{
    background:linear-gradient(135deg,#2563eb,#06b6d4);
    padding:25px;
    border-radius:15px;
    color:white;
    text-align:center;
    margin-bottom:20px;
}

.insight-box{
    background:#dcfce7;
    padding:15px;
    border-radius:10px;
    margin-bottom:10px;
}

</style>
""", unsafe_allow_html=True)

# ==================================================
# LOAD DATA
# ==================================================

df = pd.read_csv("data/day2_analysis_output.csv")

df["Date"] = pd.to_datetime(df["Date"])

# ==================================================
# SIDEBAR
# ==================================================

st.sidebar.title("📊 Dashboard Filters")

years = sorted(df["Year"].dropna().unique())

selected_year = st.sidebar.selectbox(
    "Select Year",
    years
)

filtered_df = df[df["Year"] == selected_year]

# ==================================================
# HERO SECTION
# ==================================================

st.markdown("""
<div class='hero'>
<h1>🏥 Care Transition Efficiency & Placement Outcome Analytics</h1>
<h4>AI-Powered Healthcare Intelligence Platform</h4>
<p>Monitor transitions, placements, bottlenecks and forecasts in real time</p>
</div>
""", unsafe_allow_html=True)

# ==================================================
# KPIs
# ==================================================

total_intake = int(
    filtered_df["Children apprehended and placed in CBP custody*"].sum()
)

total_transfer = int(
    filtered_df["Children transferred out of CBP custody"].sum()
)

total_discharge = int(
    filtered_df["Children discharged from HHS Care"].sum()
)

transfer_efficiency = round(
    filtered_df["Transfer_Efficiency"].mean()*100,
    2
)

pipeline_health = round(
    (
        filtered_df["Transfer_Efficiency"].mean()
        + filtered_df["Discharge_Effectiveness"].mean()
        + filtered_df["Pipeline_Throughput"].mean()
    ) / 3 * 100,
    2
)

c1,c2,c3,c4 = st.columns(4)

with c1:
    st.metric("📥 Total Intake",f"{total_intake:,}")

with c2:
    st.metric("🔄 Transfers",f"{total_transfer:,}")

with c3:
    st.metric("✅ Discharges",f"{total_discharge:,}")

with c4:
    st.metric("📈 Efficiency %",transfer_efficiency)

if pipeline_health > 80:
    st.success("🟢 System Operating Optimally")
elif pipeline_health > 60:
    st.warning("🟡 Minor Bottlenecks Detected")
else:
    st.error("🔴 Critical Bottlenecks Detected")
# ==================================================
# PIPELINE HEALTH GAUGE
# ==================================================

pipeline_health = round(
(
filtered_df["Transfer_Efficiency"].mean()
+
filtered_df["Discharge_Effectiveness"].mean()
+
filtered_df["Pipeline_Throughput"].mean()
)/3 *100
,2)

st.subheader("🏥 Pipeline Health Score")

gauge = go.Figure(go.Indicator(
    mode="gauge+number",
    value=pipeline_health,
    title={"text":"Health Score"},
    gauge={
        "axis":{"range":[0,100]},
        "bar":{"thickness":0.4},
        "steps":[
            {"range":[0,50],"color":"red"},
            {"range":[50,75],"color":"orange"},
            {"range":[75,100],"color":"green"}
        ]
    }
))

gauge.update_layout(height=350)

st.plotly_chart(
    gauge,
    use_container_width=True
)

# ==================================================
# TABS
# ==================================================

tab1,tab2,tab3,tab4 = st.tabs(
[
"📈 Dashboard",
"🔮 Forecasting",
"🤖 AI Insights",
"📄 Reports"
]
)

# ==================================================
# TAB 1
# ==================================================

with tab1:

    st.subheader("Daily Intake Trend")

    fig1 = px.line(
        filtered_df,
        x="Date",
        y="Children apprehended and placed in CBP custody*"
    )

    st.plotly_chart(fig1,use_container_width=True)

    st.subheader("Transfer Trend")

    fig2 = px.line(
        filtered_df,
        x="Date",
        y="Children transferred out of CBP custody"
    )

    st.plotly_chart(fig2,use_container_width=True)

    st.subheader("Discharge Trend")

    fig3 = px.line(
        filtered_df,
        x="Date",
        y="Children discharged from HHS Care"
    )

    st.plotly_chart(fig3,use_container_width=True)

# ==================================================
# TAB 2
# ==================================================

with tab2:

    st.subheader("30 Day Intake Forecast")

    try:

        forecast_df = pd.read_csv(
            "data/intake_forecast.csv"
        )

        forecast_df["Date"] = pd.to_datetime(
            forecast_df["Date"]
        )

        forecast_fig = px.line(
            forecast_df,
            x="Date",
            y="Forecasted_Intake",
            title="Future Intake Forecast"
        )

        st.plotly_chart(
            forecast_fig,
            use_container_width=True
        )

    except:
        st.warning(
            "Run forecasting.py first"
        )

# ==================================================
# TAB 3
# ==================================================

with tab3:

    st.subheader("🤖 AI Generated Insights")

    if transfer_efficiency > 80:
        st.success(
            "Transfer efficiency is performing strongly."
        )

    if pipeline_health > 75:
        st.success(
            "Pipeline health is excellent."
        )

    if filtered_df["Transfer_Gap"].mean() > 0:
        st.warning(
            "Transfer bottlenecks detected."
        )

    highest_month = (
        filtered_df.groupby("Month")
        ["Children discharged from HHS Care"]
        .sum()
        .idxmax()
    )

    st.info(
        f"Highest discharge month: {highest_month}"
    )

# ==================================================
# TAB 4
# ==================================================

with tab4:

    st.subheader("📄 Download Dataset")

    csv = filtered_df.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        "⬇ Download Report",
        csv,
        "care_transition_report.csv",
        "text/csv"
    )

    st.subheader("Executive Summary")

    st.success(f"""
    Total Intake: {total_intake:,}

    Total Transfers: {total_transfer:,}

    Total Discharges: {total_discharge:,}

    Average Transfer Efficiency:
    {transfer_efficiency}%

    Pipeline Health Score:
    {pipeline_health}
    """)

# ==================================================
# FOOTER
# ==================================================

st.markdown("---")

st.caption(
"""
🏆 Developed By Gokul Prasad

AI & DS | Mahendra Engineering College

Unified Mentor Internship Project 2026
"""
)