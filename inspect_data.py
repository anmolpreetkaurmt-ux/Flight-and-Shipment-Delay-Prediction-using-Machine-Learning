import pandas as pd

dataset_path = r"C:\Users\anmol\OneDrive\Desktop\internship\ECOMM DATA.xlsx"
df = pd.read_excel(dataset_path)

print("=== DATASET OVERVIEW ===")
print("Shape:", df.shape)
print("\n=== COLUMN DATA TYPES & MISSING VALUES ===")
print(df.info())

print("\n=== MISSING VALUES COUNT ===")
print(df.isnull().sum())

print("\n=== SAMPLE DATA ===")
print(df[['Order Date', 'Ship Date', 'Ship Mode', 'Order Priority', 'Shipping Cost']].head(10))

# Calculate shipping duration in days
df['Order Date'] = pd.to_datetime(df['Order Date'])
df['Ship Date'] = pd.to_datetime(df['Ship Date'])
df['Shipping_Days'] = (df['Ship Date'] - df['Order Date']).dt.days

print("\n=== SHIPPING DAYS SUMMARY ===")
print(df['Shipping_Days'].describe())
print("\nShipping Days Value Counts:")
print(df['Shipping_Days'].value_counts().sort_index())

print("\nShipping Mode vs Shipping Days (Mean):")
print(df.groupby('Ship Mode')['Shipping_Days'].value_counts())
