import pandas as pd
import numpy as np

np.random.seed(42)

patients = pd.DataFrame({
    "HR": np.random.randint(60, 160, 100),
    "RR": np.random.randint(50, 140, 100),
    "Lactate": np.random.uniform(0, 8, 100)
})

high_hr = patients["HR"] > 100
low_rr = patients["RR"] < 90
high_lactate = patients["Lactate"] > 2

patients["Risk_Score"] = (
    high_hr.astype(int)
    + low_rr.astype(int)
    + high_lactate.astype(int)
)

def risk_class(score):
    if score <= 1:
        return "low"
    elif score == 2:
        return "medium"
    return "high"

patients["Risk_Class"] = (
    patients["Risk_Score"]
    .apply(risk_class)
)

patients = patients.sort_values(
    "Risk_Score",
    ascending=False
)

print(
    patients[
        patients["Risk_Score"] >= 2
    ]
)

high_risk_score = patients[
    patients["Risk_Score"] >= 2
]

print(
    high_risk_score["Lactate"].mean()
)