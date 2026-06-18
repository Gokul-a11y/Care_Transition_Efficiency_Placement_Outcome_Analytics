import pandas as pd
from sklearn.linear_model import LinearRegression
import numpy as np

df = pd.read_csv("data/day2_analysis_output.csv")

df["Date"] = pd.to_datetime(df["Date"])

daily = (
    df.groupby("Date")
    ["Children apprehended and placed in CBP custody*"]
    .sum()
    .reset_index()
)

daily["Day_Number"] = np.arange(len(daily))

X = daily[["Day_Number"]]
y = daily["Children apprehended and placed in CBP custody*"]

model = LinearRegression()
model.fit(X, y)

future_days = 30

future_x = np.arange(
    len(daily),
    len(daily) + future_days
).reshape(-1, 1)

future_predictions = model.predict(future_x)

future_dates = pd.date_range(
    start=daily["Date"].max(),
    periods=future_days + 1,
    freq="D"
)[1:]

forecast_df = pd.DataFrame({
    "Date": future_dates,
    "Forecasted_Intake": future_predictions
})

forecast_df.to_csv(
    "data/intake_forecast.csv",
    index=False
)

print("Forecast Generated Successfully")