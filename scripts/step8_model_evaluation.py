import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix, classification_report, roc_curve, auc

# Load test labels and predictions
preds_df = pd.read_csv(r"c:\Users\anmol\OneDrive\Desktop\internship\project_internship2\test_predictions.csv")
y_test = preds_df['y_test']
y_pred = preds_df['y_pred']
y_pred_proba = preds_df['y_pred_proba']

# Calculate Classification Metrics
acc = accuracy_score(y_test, y_pred)
prec = precision_score(y_test, y_pred)
rec = recall_score(y_test, y_pred)
f1 = f1_score(y_test, y_pred)

print("=== CLASSIFICATION PERFORMANCE METRICS ===")
print(f"Accuracy : {acc:.4f} ({acc*100:.2f}%)")
print(f"Precision: {prec:.4f} ({prec*100:.2f}%)")
print(f"Recall   : {rec:.4f} ({rec*100:.2f}%)")
print(f"F1-Score : {f1:.4f} ({f1*100:.2f}%)")

print("\n=== CLASSIFICATION REPORT ===")
print(classification_report(y_test, y_pred, target_names=['On-Time (0)', 'Delayed (1)']))

# Confusion Matrix
cm = confusion_matrix(y_test, y_pred)
tn, fp, fn, tp = cm.ravel()
print("=== CONFUSION MATRIX BREAKDOWN ===")
print(f"True Negatives  (TN - Correctly On-Time): {tn}")
print(f"False Positives (FP - False Delay Alarm): {fp}")
print(f"False Negatives (FN - Missed Delays)    : {fn}")
print(f"True Positives  (TP - Correctly Delayed): {tp}")

# ----------------------------------------------------
# Matplotlib Plot 1: Confusion Matrix Visualization
# ----------------------------------------------------
plt.figure(figsize=(7, 6))
plt.imshow(cm, interpolation='nearest', cmap=plt.cm.Blues)
plt.title('Confusion Matrix — Flight/Shipment Delay', fontsize=14, fontweight='bold', pad=15)
plt.colorbar()

tick_marks = np.arange(2)
plt.xticks(tick_marks, ['On-Time (0)', 'Delayed (1)'], fontsize=11)
plt.yticks(tick_marks, ['On-Time (0)', 'Delayed (1)'], fontsize=11)

# Annotate values inside matrix squares
thresh = cm.max() / 2.
for i in range(2):
    for j in range(2):
        plt.text(j, i, f"{cm[i, j]:,}",
                 horizontalalignment="center",
                 color="white" if cm[i, j] > thresh else "black",
                 fontsize=14, fontweight='bold')

plt.ylabel('Actual Label', fontsize=12)
plt.xlabel('Predicted Label', fontsize=12)
plt.tight_layout()
plt.savefig(r"c:\Users\anmol\OneDrive\Desktop\internship\project_internship2\images\7_confusion_matrix.png", dpi=300)
plt.close()

# ----------------------------------------------------
# Matplotlib Plot 2: ROC Curve
# ----------------------------------------------------
fpr, tpr, thresholds = roc_curve(y_test, y_pred_proba)
roc_auc = auc(fpr, tpr)

plt.figure(figsize=(7, 6))
plt.plot(fpr, tpr, color='#2980b9', lw=2.5, label=f'ROC Curve (AUC = {roc_auc:.4f})')
plt.plot([0, 1], [0, 1], color='#7f8c8d', lw=1.5, linestyle='--', label='Random Chance (AUC = 0.50)')
plt.xlim([0.0, 1.0])
plt.ylim([0.0, 1.05])
plt.xlabel('False Positive Rate (1 - Specificity)', fontsize=11)
plt.ylabel('True Positive Rate (Recall)', fontsize=11)
plt.title('Receiver Operating Characteristic (ROC) Curve', fontsize=14, fontweight='bold', pad=15)
plt.legend(loc="lower right", fontsize=11)
plt.grid(True, linestyle='--', alpha=0.5)
plt.tight_layout()
plt.savefig(r"c:\Users\anmol\OneDrive\Desktop\internship\project_internship2\images\8_roc_curve.png", dpi=300)
plt.close()

print("\nSaved Confusion Matrix and ROC Curve plots to images/ directory!")
