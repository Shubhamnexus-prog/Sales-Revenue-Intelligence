import pandas as pd
from statsmodels.tsa.holtwinters import ExponentialSmoothing
from config import PROCESSED, REPORTS

def forecast_monthly_revenue(path=PROCESSED/"sales_clean.csv", periods=6):
    df = pd.read_csv(path, parse_dates=["order_date"])
    monthly = df.set_index("order_date").resample("MS")["revenue"].sum().asfreq("MS").fillna(0)
    # A simple baseline forecast; evaluate it before using for business decisions.
    model = ExponentialSmoothing(monthly, trend="add", seasonal=None,
                                 initialization_method="estimated").fit()
    forecast = model.forecast(periods).rename("forecast_revenue").reset_index()
    forecast.columns = ["month","forecast_revenue"]
    REPORTS.mkdir(exist_ok=True)
    forecast.to_csv(REPORTS/"revenue_forecast.csv", index=False)
    return forecast

if __name__ == "__main__":
    print(forecast_monthly_revenue().to_string(index=False))
