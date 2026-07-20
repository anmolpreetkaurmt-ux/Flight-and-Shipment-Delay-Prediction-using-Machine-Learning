import pandas as pd
from sklearn.model_selection import train_test_split

# Load ML-ready dataset
df = pd.read_csv(r"c:\Users\anmol\OneDrive\Desktop\internship\project_internship2\ml_ready_flights.csv")

# Separate Feature Matrix (X) and Target Vector (y)
X = df.drop(columns=['Is_Delayed'])
y = df['Is_Delayed']

# Perform Train-Test Split (80% Train, 20% Test)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, 
    test_size=0.20, 
    random_state=42, 
    stratify=y
)

print("=== TRAIN-TEST SPLIT SUMMARY ===")
print("Total dataset size:", len(df))
print(f"Training set size (80%): {X_train.shape[0]} rows, {X_train.shape[1]} features")
print(f"Testing set size  (20%): {X_test.shape[0]} rows, {X_test.shape[1]} features")

print("\n=== TARGET CLASS DISTRIBUTION ===")
print("y_train proportion (Delayed=1):", y_train.mean().round(4))
print("y_test proportion  (Delayed=1):", y_test.mean().round(4))

# Save split data into temporary files for training and evaluation
X_train.to_csv(r"c:\Users\anmol\OneDrive\Desktop\internship\project_internship2\X_train.csv", index=False)
X_test.to_csv(r"c:\Users\anmol\OneDrive\Desktop\internship\project_internship2\X_test.csv", index=False)
y_train.to_csv(r"c:\Users\anmol\OneDrive\Desktop\internship\project_internship2\y_train.csv", index=False)
y_test.to_csv(r"c:\Users\anmol\OneDrive\Desktop\internship\project_internship2\y_test.csv", index=False)
print("\nTrain-Test split completed and datasets saved successfully!")
