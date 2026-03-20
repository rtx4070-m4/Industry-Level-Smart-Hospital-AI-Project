import pandas as pd

def roi_model(df, reduction=0.25, revenue_per_bed=5000):
    baseline = df['los_days'].mean()
    improved = baseline*(1-reduction)
    beds = len(df)/baseline
    new_beds = len(df)/improved
    revenue_gain = (new_beds - beds)*revenue_per_bed*365
    return {"baseline_los":baseline,"improved_los":improved,"annual_revenue_gain":revenue_gain}
