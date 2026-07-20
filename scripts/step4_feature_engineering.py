import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder
import joblib
import os

# Load cleaned dataset
df = pd.read_csv(r"c:\Users\anmol\OneDrive\Desktop\internship\project_internship2\cleaned_flights.csv")

print("Initial Cleaned Dataset Shape:", df.shape)

# Define columns to drop (identifiers, raw date timestamps, and target-leakage features)
# Note: 'Shipping_Days' and 'Expected_Days' MUST be dropped to prevent Target Leakage!
columns_to_drop = [
    'Row ID', 'Order ID', 'Customer ID', 'Customer Name', 
    'Product ID', 'Product Name', 'City', 'State', 
    'Order Date', 'Ship Date', 'Shipping_Days', 'Expected_Days'
]

df_ml = df.drop(columns=columns_to_drop)

print("Shape after dropping identifier & date leakage columns:", df_ml.shape)
print("Remaining columns:", df_ml.columns.tolist())

# Categorical columns to encode
categorical_cols = ['Ship Mode', 'Segment', 'Country', 'Market', 'Region', 'Category', 'Sub-Category', 'Order Priority']

# Dictionary to store fitted LabelEncoders so we can save them for predict.py later!
encoders = {}

for col in categorical_cols:
    le = LabelEncoder()
    df_ml[col] = le.fit_transform(df_ml[col].astype(str))
    encoders[col] = le

print("\nCategorical variables encoded successfully!")

# Save encoders
os.makedirs(r"c:\Users\anmol\OneDrive\Desktop\internship\project_internship2\models", exist_ok=True)
joblib.dump(encoders, r"c:\Users\anmol\OneDrive\Desktop\internship\project_internship2\models\encoders.joblib")
print("Saved encoders to models/encoders.joblib")

# Save ML-ready dataset
df_ml.to_csv(r"c:\Users\anmol\OneDrive\Desktop\internship\project_internship2\ml_ready_flights.csv", index=False)
print("Saved ML-ready dataset to ml_ready_flights.csv. Final Shape:", df_ml.shape)
