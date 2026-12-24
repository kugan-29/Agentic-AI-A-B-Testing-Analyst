import pandas as pd
from scipy.stats import chisquare
from statsmodels.stats.proportion import proportions_ztest, confint_proportions_2indep
from load_data import engine_for

def get_data():
    try:
        return pd.read_sql("SELECT * FROM cookie_cats", engine_for("ab_test"))
    except Exception:
        return pd.read_csv("cookie_cats.csv")

def split_check(df):
    counts = df["version"].value_counts()
    return float(chisquare(counts).pvalue)

def compare(df, metric):
    a = df[df["version"] == "gate_30"][metric]
    b = df[df["version"] == "gate_40"][metric]
    _, p = proportions_ztest([b.sum(), a.sum()], [len(b), len(a)])
    low, high = confint_proportions_2indep(b.sum(), len(b), a.sum(), len(a))
    return {"metric": metric,
            "diff_pct": round(float(b.mean() - a.mean()) * 100, 2),
            "p_value": round(float(p), 4),
            "ci_pct": (round(float(low) * 100, 2), round(float(high) * 100, 2))}

if __name__ == "__main__":
    df = get_data()
    print("Split p-value:", round(split_check(df), 4))
    print(compare(df, "retention_1"))
    print(compare(df, "retention_7"))