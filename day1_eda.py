# =====================================================
# CARE TRANSITION EFFICIENCY & PLACEMENT OUTCOME ANALYTICS
# DAY 1 - DATA CLEANING + EDA + KPI CREATION
# =====================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

pd.set_option("display.max_columns", None)

print("=" * 60)
print("CARE TRANSITION ANALYTICS PROJECT")
print("=" * 60)

# =====================================================
# LOAD DATASET
# =====================================================

file_path = "data/HHS_Unaccompanied_Alien_Children_Program.csv"

df = pd.read_csv(file_path)

print("\nDataset Loaded Successfully")
print("Shape:", df.shape)

# =====================================================
# COLUMN NAMES
# =====================================================

print("\nColumns:")
for col in df.columns:
    print(col)

# =====================================================
# BASIC INFO
# =====================================================

print("\nDataset Info:")
print(df.info())

# =====================================================
# MISSING VALUES
# =====================================================

print("\nMissing Values:")
print(df.isnull().sum())

# =====================================================
# DUPLICATES
# =====================================================

print("\nDuplicate Rows:", df.duplicated().sum())

# =====================================================
# DATE CONVERSION
# =====================================================

date_col = df.columns[0]

df[date_col] = pd.to_datetime(df[date_col], errors="coerce")

# =====================================================
# CONVERT NUMERIC COLUMNS
# =====================================================

numeric_cols = []

for col in df.columns:

    if col != date_col:

        # remove commas if present
        df[col] = (
            df[col]
            .astype(str)
            .str.replace(",", "", regex=False)
            .str.strip()
        )

        df[col] = pd.to_numeric(df[col], errors="coerce")

        numeric_cols.append(col)

# fill missing values

df[numeric_cols] = df[numeric_cols].fillna(0)

print("\nNumeric Conversion Completed")

print(df[numeric_cols].dtypes)

# =====================================================
# FEATURE ENGINEERING
# =====================================================

df["Year"] = df[date_col].dt.year
df["Month"] = df[date_col].dt.month
df["Month_Name"] = df[date_col].dt.month_name()
df["Weekday"] = df[date_col].dt.day_name()

# =====================================================
# FIND ACTUAL COLUMN NAMES
# =====================================================

print("\nUsing Dataset Columns:")
for i, col in enumerate(df.columns):
    print(i, ":", col)

# =====================================================
# MANUALLY MAP COLUMNS
# =====================================================

intake_col = df.columns[1]
cbp_col = df.columns[2]
transfer_col = df.columns[3]
hhs_col = df.columns[4]
discharge_col = df.columns[5]

# =====================================================
# KPI 1
# =====================================================

df["Transfer_Efficiency"] = (
    df[transfer_col]
    /
    (df[cbp_col] + 1)
)

# =====================================================
# KPI 2
# =====================================================

df["Discharge_Effectiveness"] = (
    df[discharge_col]
    /
    (df[hhs_col] + 1)
)

# =====================================================
# KPI 3
# =====================================================

df["Pipeline_Throughput"] = (
    df[discharge_col]
    /
    (df[intake_col] + 1)
)

# =====================================================
# KPI 4
# =====================================================

df["Backlog_Rate"] = (
    df[cbp_col]
    -
    df[transfer_col]
)

# =====================================================
# KPI SUMMARY
# =====================================================

print("\nKPI SUMMARY")

print(
    "Average Transfer Efficiency:",
    round(df["Transfer_Efficiency"].mean(), 3)
)

print(
    "Average Discharge Effectiveness:",
    round(df["Discharge_Effectiveness"].mean(), 3)
)

print(
    "Average Pipeline Throughput:",
    round(df["Pipeline_Throughput"].mean(), 3)
)

# =====================================================
# DESCRIPTIVE STATISTICS
# =====================================================

print("\nStatistical Summary")

print(df[numeric_cols].describe())

# =====================================================
# SAVE CLEAN DATASET
# =====================================================

df.to_csv(
    "data/cleaned_care_transition.csv",
    index=False
)

print("\nClean Dataset Saved Successfully")

# =====================================================
# VISUALIZATION 1
# =====================================================

plt.figure(figsize=(14, 6))

plt.plot(df[date_col], df[intake_col])

plt.title("Daily Intake Trend")
plt.xlabel("Date")
plt.ylabel("Children Intake")
plt.grid(True)

plt.savefig("assets/chart_name.png")
plt.close()

# =====================================================
# VISUALIZATION 2
# =====================================================

plt.figure(figsize=(14, 6))

plt.plot(df[date_col], df[cbp_col])

plt.title("Children in CBP Custody")
plt.xlabel("Date")
plt.ylabel("Count")
plt.grid(True)

plt.savefig("assets/chart_name.png")
plt.close()

# =====================================================
# VISUALIZATION 3
# =====================================================

plt.figure(figsize=(14, 6))

plt.plot(df[date_col], df[hhs_col])

plt.title("Children in HHS Care")
plt.xlabel("Date")
plt.ylabel("Count")
plt.grid(True)

plt.savefig("assets/chart_name.png")
plt.close()

# =====================================================
# CORRELATION HEATMAP
# =====================================================

plt.figure(figsize=(10, 8))

sns.heatmap(
    df[numeric_cols].corr(),
    annot=True,
    cmap="coolwarm"
)

plt.title("Correlation Heatmap")

plt.savefig("assets/chart_name.png")
plt.close()

# =====================================================
# TOP 10 BACKLOG DAYS
# =====================================================

print("\nTop 10 Backlog Days")

print(
    df.nlargest(
        10,
        "Backlog_Rate"
    )[[date_col, "Backlog_Rate"]]
)

print("\nDAY 1 COMPLETED SUCCESSFULLY")
print("=" * 60)
print("\nDataset Shape:", df.shape)

print("\nFirst 5 Rows:")
print(df.head())

print("\nColumn Names:")
print(df.columns.tolist())