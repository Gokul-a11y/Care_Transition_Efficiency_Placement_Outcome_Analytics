# =====================================================
# DAY 2 - ADVANCED EDA & BOTTLENECK DETECTION
# =====================================================

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# =====================================================
# LOAD CLEAN DATASET
# =====================================================

df = pd.read_csv("data/cleaned_care_transition.csv")

df["Date"] = pd.to_datetime(df["Date"])

print("="*60)
print("ADVANCED EDA ANALYSIS")
print("="*60)

# =====================================================
# MONTHLY ANALYSIS
# =====================================================

monthly_data = df.groupby(["Year", "Month"]).agg({
    "Children apprehended and placed in CBP custody*":"sum",
    "Children transferred out of CBP custody":"sum",
    "Children discharged from HHS Care":"sum"
}).reset_index()

print("\nMonthly Summary:")
print(monthly_data.head())

# =====================================================
# MONTHLY INTAKE TREND
# =====================================================

plt.figure(figsize=(14,6))

plt.plot(
    monthly_data.index,
    monthly_data["Children apprehended and placed in CBP custody*"]
)

plt.title("Monthly Intake Trend")
plt.xlabel("Month")
plt.ylabel("Total Intake")

plt.savefig("assets/monthly_intake_trend.png")
plt.close()

# =====================================================
# MONTHLY TRANSFER TREND
# =====================================================

plt.figure(figsize=(14,6))

plt.plot(
    monthly_data.index,
    monthly_data["Children transferred out of CBP custody"]
)

plt.title("Monthly Transfer Trend")
plt.xlabel("Month")
plt.ylabel("Transfers")

plt.savefig("assets/monthly_transfer_trend.png")
plt.close()

# =====================================================
# MONTHLY DISCHARGE TREND
# =====================================================

plt.figure(figsize=(14,6))

plt.plot(
    monthly_data.index,
    monthly_data["Children discharged from HHS Care"]
)

plt.title("Monthly Discharge Trend")
plt.xlabel("Month")
plt.ylabel("Discharges")

plt.savefig("assets/monthly_discharge_trend.png")
plt.close()

# =====================================================
# BOTTLENECK DETECTION
# =====================================================

df["Transfer_Gap"] = (
    df["Children apprehended and placed in CBP custody*"]
    -
    df["Children transferred out of CBP custody"]
)

df["Placement_Gap"] = (
    df["Children transferred out of CBP custody"]
    -
    df["Children discharged from HHS Care"]
)

# =====================================================
# HIGH BOTTLENECK DAYS
# =====================================================

high_bottleneck = df.nlargest(10, "Transfer_Gap")

print("\nTOP 10 BOTTLENECK DAYS")
print(
    high_bottleneck[
        [
            "Date",
            "Transfer_Gap"
        ]
    ]
)

# =====================================================
# BOTTLENECK CHART
# =====================================================

plt.figure(figsize=(14,6))

plt.plot(
    df["Date"],
    df["Transfer_Gap"]
)

plt.title("Transfer Gap Analysis")
plt.xlabel("Date")
plt.ylabel("Gap")

plt.savefig("assets/bottleneck_analysis.png")
plt.close()

# =====================================================
# PIPELINE HEALTH SCORE
# =====================================================

transfer_score = (
    df["Transfer_Efficiency"].mean()
)

discharge_score = (
    df["Discharge_Effectiveness"].mean()
)

throughput_score = (
    df["Pipeline_Throughput"].mean()
)

pipeline_health = (
    transfer_score +
    discharge_score +
    throughput_score
) / 3

pipeline_health = round(
    pipeline_health * 100,
    2
)

print("\nPipeline Health Score:")
print(pipeline_health)

# =====================================================
# HEALTH CATEGORY
# =====================================================

if pipeline_health >= 70:
    health_status = "HEALTHY"

elif pipeline_health >= 40:
    health_status = "MODERATE"

else:
    health_status = "CRITICAL"

print("\nPipeline Status:")
print(health_status)

# =====================================================
# BEST MONTH
# =====================================================

best_month = monthly_data.loc[
    monthly_data[
        "Children discharged from HHS Care"
    ].idxmax()
]

print("\nBEST PERFORMANCE MONTH")
print(best_month)

# =====================================================
# WORST MONTH
# =====================================================

worst_month = monthly_data.loc[
    monthly_data[
        "Children discharged from HHS Care"
    ].idxmin()
]

print("\nLOWEST PERFORMANCE MONTH")
print(worst_month)

# =====================================================
# GENERATE INSIGHTS
# =====================================================

insights = []

if pipeline_health > 70:
    insights.append(
        "Pipeline operating efficiently."
    )

if pipeline_health < 70:
    insights.append(
        "Pipeline efficiency requires improvement."
    )

if df["Transfer_Gap"].mean() > 0:
    insights.append(
        "Transfer bottlenecks detected."
    )

if df["Placement_Gap"].mean() > 0:
    insights.append(
        "Placement delays detected."
    )

print("\nPROJECT INSIGHTS")
for i in insights:
    print("-", i)

# =====================================================
# SAVE OUTPUT
# =====================================================

df.to_csv(
    "data/day2_analysis_output.csv",
    index=False
)

print("\nDay 2 Completed Successfully")
print("="*60)