import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import joblib

# Load trained Random Forest Model and Feature Names
rf_model = joblib.load(r"c:\Users\anmol\OneDrive\Desktop\internship\project_internship2\models\random_forest_model.joblib")
X_train = pd.read_csv(r"c:\Users\anmol\OneDrive\Desktop\internship\project_internship2\X_train.csv")

# Extract feature importances
importances = rf_model.feature_importances_
feature_names = X_train.columns

# Create Pandas Series sorted in descending order
feat_importances = pd.Series(importances, index=feature_names).sort_values(ascending=True)

print("=== RANDOM FOREST FEATURE IMPORTANCES ===")
print(feat_importances.sort_values(ascending=False))

# ----------------------------------------------------
# Matplotlib Plot: Horizontal Bar Chart of Feature Importances
# ----------------------------------------------------
plt.figure(figsize=(9, 6.5))
bars = plt.barh(feat_importances.index, feat_importances.values * 100, color='#27ae60', edgecolor='black', height=0.65)
plt.title('Random Forest Feature Importance (%)', fontsize=14, fontweight='bold', pad=15)
plt.xlabel('Importance Percentage (%)', fontsize=11)
plt.ylabel('Features', fontsize=11)

# Annotate percentage values on top of bars
for bar in bars:
    xval = bar.get_width()
    plt.text(xval + 0.2, bar.get_y() + bar.get_height()/2.0, f"{xval:.2f}%", ha='left', va='center', fontsize=9, fontweight='bold')

plt.xlim(0, max(feat_importances.values * 100) + 3)
plt.grid(axis='x', linestyle='--', alpha=0.5)
plt.tight_layout()
plt.savefig(r"c:\Users\anmol\OneDrive\Desktop\internship\project_internship2\images\9_feature_importance.png", dpi=300)
plt.close()

print("\nFeature Importance chart saved successfully to images/9_feature_importance.png!")
