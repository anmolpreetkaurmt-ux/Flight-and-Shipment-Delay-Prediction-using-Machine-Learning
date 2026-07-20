import pandas as pd
import numpy as np

dataset_path = r"C:\Users\anmol\OneDrive\Desktop\internship\ECOMM DATA.xlsx"
df = pd.read_excel(dataset_path)

print("--- 1. INITIAL MISSING VALUES ---")
print(df.isnull().sum()[df.isnull().sum() > 0])

print("\n--- 2. INITIAL DUPLICATES ---")
print("Duplicates count:", df.duplicated().sum())

# Drop Postal Code
df_clean = df.drop(columns=['Postal Code'])

# Convert dates
df_clean['Order Date'] = pd.to_datetime(df_clean['Order Date'])
df_clean['Ship Date'] = pd.to_datetime(df_clean['Ship Date'])

# Calculate Shipping Days
df_clean['Shipping_Days'] = (df_clean['Ship Date'] - df_clean['Order Date']).dt.days

print("\n--- 3. CHECK NEGATIVE SHIPPING DAYS (ANOMALIES) ---")
anomalies = df_clean[df_clean['Shipping_Days'] < 0]
print("Anomalous rows where Ship Date < Order Date:", len(anomalies))

# Define SLA mapping
sla_map = {
    'Same Day': 0,
    'First Class': 2,
    'Second Class': 3,
    'Standard Class': 4
}

df_clean['Expected_Days'] = df_clean['Ship Mode'].map(sla_map)
df_clean['Is_Delayed'] = (df_clean['Shipping_Days'] > df_clean['Expected_Days']).astype(int)

print("\n--- 4. TARGET DISTRIBUTION (Is_Delayed) ---")
print(df_clean['Is_Delayed'].value_counts())
print("Delay percentage:", (df_clean['Is_Delayed'].mean() * 100).round(2), "%")

print("\n--- 5. DATE FEATURES ---")
df_clean['Order_Year'] = df_clean['Order Date'].dt.year
df_clean['Order_Month'] = df_clean['Order Date'].dt.month
df_clean['Order_Day'] = df_clean['Order Date'].dt.day
df_clean['Order_DayOfWeek'] = df_clean['Order Date'].dt.dayofweek
df_clean['Order_IsWeekend'] = df_clean['Order_DayOfWeek'].isin([5, 6]).astype(int)

print("Features extracted successfully. Cleaned Shape:", df_clean.shape)

# Save cleaned dataset for upcoming steps
df_clean.to_csv(r"c:\Users\anmol\OneDrive\Desktop\internship\project_internship2\cleaned_flights.csv", index=False)
print("Saved cleaned dataset to cleaned_flights.csv")
