# Flight and Shipment Delay Prediction using Machine Learning

**Abstract**—Flight and logistics schedule delay prediction plays an essential role in modern transportation management and supply chain analytics. Unanticipated delays increase operational expenses and impair customer experience. In this study, we implement an end-to-end machine learning framework using a Random Forest Classifier to predict delivery delays across a multi-regional dataset of 51,291 order records. Data cleaning, Service Level Agreement (SLA) target formulation, feature engineering, and label encoding were systematically executed. Experimental evaluation on an 80/20 stratified test split demonstrates an overall classification accuracy of 71.43% and a recall of 79.89% for detecting delayed orders. Feature importance evaluation reveals that order priority, shipment mode, and shipping freight cost contribute over 50% of the model's decision weight. A Flask web interface was also integrated to provide user input handling and real-time inference.

**Keywords**—Machine Learning, Random Forest Classifier, Flight and Shipment Delay Prediction, Supply Chain Analytics, Feature Importance, Flask, Supervised Classification.

---

## I. INTRODUCTION
In airline schedules and global logistics, adhering to delivery promises is critical. Predicting potential delays prior to departure or dispatch enables operators to re-prioritize processing queues, adjust service tiers, and notify customers proactively. This project applies supervised machine learning classification techniques to predict binary delay outcomes ($y \in \{0, 1\}$).

---

## II. DATASET & PREPROCESSING

### A. Dataset Description
The dataset comprises 51,291 transaction records containing 24 initial features, including timestamp data, geographic metadata, product classifications, sales values, and shipment modes.

### B. Preprocessing & SLA Target Formulation
1. **Missing Data Handling**: Features with high missingness (`Postal Code` with 80.5% missing rows) were dropped to eliminate data noise.
2. **Date Feature Extraction**: Calendar components (`Order_Year`, `Order_Month`, `Order_Day`, `Order_DayOfWeek`, `Order_IsWeekend`) were derived from timestamp fields.
3. **SLA Target Mapping**: Transit duration ($\Delta t = t_{\text{ship}} - t_{\text{order}}$) was benchmarked against service level agreements per shipment mode (`Same Day`: 0 days, `First Class`: 2 days, `Second Class`: 3 days, `Standard Class`: 4 days). The binary target $y$ was defined as:
$$y = \begin{cases} 1 & \text{if } \Delta t > \text{SLA}_{\text{expected}} \\ 0 & \text{otherwise} \end{cases}$$
4. **Target Leakage Prevention**: Features directly exposing $\Delta t$ were removed prior to model training.

---

## III. METHODOLOGY

### A. Label Encoding
Categorical variables ($8$ features) were converted into discrete numerical indices using Scikit-Learn `LabelEncoder`.

### B. Random Forest Classifier
A Random Forest ensemble of $N = 100$ decision trees was trained. Tree depth was capped at $d_{\text{max}} = 15$ with a minimum split threshold of $s_{\text{min}} = 5$ to prevent overfitting.

---

## IV. EXPERIMENTAL RESULTS & EVALUATION

### A. Performance Metrics
Evaluating on an 80/20 stratified test set ($10,259$ samples) yielded:

- **Accuracy**: $71.43\%$
- **Precision**: $68.22\%$
- **Recall**: $79.89\%$
- **F1-Score**: $73.60\%$

```
Confusion Matrix Breakdown:
┌─────────────────┬──────────────────┐
│  TN = 3,247     │   FP = 1,899     │
├─────────────────┼──────────────────┤
│  FN = 1,033     │   TP = 4,080     │
└─────────────────┴──────────────────┘
```

### B. Feature Importance Analysis
Gini impurity reduction results highlight **Order Priority** ($32.49\%$), **Ship Mode** ($11.09\%$), and **Shipping Cost** ($7.31\%$) as the primary predictive drivers.

---

## V. FLASK APPLICATION INTEGRATION
A Flask web application (`app.py`) was integrated to handle user form submissions, apply saved `LabelEncoder` objects, pass 18-feature data frames to the saved `Joblib` model, and render prediction results (`result.html`) with confidence score estimates.

---

## VI. CONCLUSION
This project delivers an internship-ready Machine Learning and Web Application solution for flight and shipment delay prediction. Achieving a high recall of $79.89\%$, the model successfully identifies ~80% of delayed shipments prior to dispatch.
