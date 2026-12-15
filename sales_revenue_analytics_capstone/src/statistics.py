import pandas as pd
from scipy.stats import spearmanr, mannwhitneyu
from config import PROCESSED, REPORTS

def run_tests(path=PROCESSED/"sales_clean.csv"):
    df = pd.read_csv(path)
    REPORTS.mkdir(exist_ok=True)
    # Association is not causation: descriptive rank correlation only.
    rho, p_value = spearmanr(df["discount_pct"], df["profit_margin"], nan_policy="omit")
    result = pd.DataFrame([{
        "test": "Spearman correlation: discount vs row-level profit margin",
        "statistic": rho, "p_value": p_value,
        "interpretation_note": "Association only; confounding and transaction mix may explain relationship."
    }])
    result.to_csv(REPORTS/"statistical_test_results.csv", index=False)
    print(result.to_string(index=False))

if __name__ == "__main__":
    run_tests()
