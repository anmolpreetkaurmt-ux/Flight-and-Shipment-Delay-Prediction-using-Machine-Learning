import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib

# Load train and test splits
X_train = pd.read_csv(r"c:\Users\anmol\OneDrive\Desktop\internship\project_internship2\X_train.csv")
X_test = pd.read_csv(r"c:\Users\anmol\OneDrive\Desktop\internship\project_internship2\X_test.csv")
y_train = pd.read_csv(r"c:\Users\anmol\OneDrive\Desktop\internship\project_internship2\y_train.csv")['Is_Delayed']
y_test = pd.read_csv(r"c:\Users\anmol\OneDrive\Desktop\internship\project_internship2\y_test.csv")['Is_Delayed']

print("Training Random Forest Classifier on 41,032 training samples...")

# Instantiate Random Forest Classifier with specified hyperparameters
rf_model = RandomForestClassifier(
    n_estimators=100,      # Number of decision trees in the forest
    max_depth=15,          # Maximum depth of each decision tree
    min_samples_split=5,   # Minimum samples required to split an internal node
    random_state=42,       # Seed for reproducibility
    n_jobs=-1              # Use all CPU cores for parallel execution
)

# Train the model on training data
rf_model.fit(X_train, y_train)
print("Model training completed successfully!")

# Make predictions on test set
y_pred = rf_model.predict(X_test)
y_pred_proba = rf_model.predict_proba(X_test)[:, 1]

# Save model and test predictions for Step 8 evaluation
joblib.dump(rf_model, r"c:\Users\anmol\OneDrive\Desktop\internship\project_internship2\models\random_forest_model.joblib")
pd.DataFrame({'y_test': y_test, 'y_pred': y_pred, 'y_pred_proba': y_pred_proba}).to_csv(
    r"c:\Users\anmol\OneDrive\Desktop\internship\project_internship2\test_predictions.csv", index=False
)

print("Saved trained model to models/random_forest_model.joblib")
print("Saved predictions to test_predictions.csv")
