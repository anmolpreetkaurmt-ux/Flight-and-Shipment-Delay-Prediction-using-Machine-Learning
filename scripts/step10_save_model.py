import joblib
import pandas as pd
import os

# Define paths
model_path = r"c:\Users\anmol\OneDrive\Desktop\internship\project_internship2\models\random_forest_model.joblib"
encoders_path = r"c:\Users\anmol\OneDrive\Desktop\internship\project_internship2\models\encoders.joblib"

# Check if model directory and files exist
print("=== VERIFYING MODEL ARTIFACTS ===")
print("Model file exists:", os.path.exists(model_path), f"({os.path.getsize(model_path) / (1024*1024):.2f} MB)")
print("Encoders file exists:", os.path.exists(encoders_path), f"({os.path.getsize(encoders_path) / 1024:.2f} KB)")

# Test loading the model and encoders
loaded_model = joblib.load(model_path)
loaded_encoders = joblib.load(encoders_path)

print("\nModel and Encoders loaded successfully from disk!")
print("Model type:", type(loaded_model))
print("Loaded encoders for features:", list(loaded_encoders.keys()))

# Load 1 sample row from test set to verify prediction on loaded model
X_test = pd.read_csv(r"c:\Users\anmol\OneDrive\Desktop\internship\project_internship2\X_test.csv")
sample_input = X_test.iloc[[0]]

sample_pred = loaded_model.predict(sample_input)[0]
sample_prob = loaded_model.predict_proba(sample_input)[0][1]

status = "Delayed (1)" if sample_pred == 1 else "On-Time (0)"
print(f"\nTest Prediction using Loaded Model:")
print(f"Predicted Status: {status}")
print(f"Delay Probability: {sample_prob*100:.2f}%")
