import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier

# Load ML-ready dataset
df = pd.read_csv(r"c:\Users\anmol\OneDrive\Desktop\internship\project_internship2\ml_ready_flights.csv")

X = df.drop(columns=['Is_Delayed'])
y = df['Is_Delayed']

# Compute Pearson Correlation with Target
correlations = X.apply(lambda col: col.corr(y)).abs().sort_values(ascending=False)
print("=== ABSOLUTE CORRELATION WITH TARGET (Is_Delayed) ===")
print(correlations)

# Quick Random Forest Baseline for Feature Importance
rf = RandomForestClassifier(n_estimators=100, random_state=42)
rf.fit(X, y)

importances = pd.Series(rf.feature_importances_, index=X.columns).sort_values(ascending=False)
print("\n=== RANDOM FOREST FEATURE IMPORTANCE ===")
print(importances)
