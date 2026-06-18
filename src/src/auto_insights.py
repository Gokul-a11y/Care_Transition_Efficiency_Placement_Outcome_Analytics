import pandas as pd

df = pd.read_csv(
    "data/day2_analysis_output.csv"
)

def generate_insights():

    insights = []

    if df["Transfer_Efficiency"].mean() > 0.8:
        insights.append(
            "Transfer efficiency is performing strongly."
        )

    if df["Placement_Gap"].mean() > 0:
        insights.append(
            "Placement delays are present."
        )

    highest_month = (
        df.groupby("Month")
        ["Children discharged from HHS Care"]
        .sum()
        .idxmax()
    )

    insights.append(
        f"Highest discharge month: {highest_month}"
    )

    return insights