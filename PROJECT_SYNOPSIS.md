# PROJECT SYNOPSIS

## Project Title
**Flight and Shipment Delay Prediction using Machine Learning**

## Domain
Machine Learning / Data Science / Logistics & Transportation Analytics

---

## 1. Introduction
Flight and logistics delivery delays introduce operational bottlenecks and decrease customer satisfaction. Machine learning classification models can predict potential delivery delays prior to dispatch, allowing logistics and schedule coordinators to optimize queue priorities and adjust shipping tiers proactively.

## 2. Project Objective
To construct an end-to-end binary classification model using **Random Forest Classifier** and an interactive **Flask Web Interface** that predicts whether a flight or shipment order will be delayed (`1`) or delivered on-time (`0`) based on 18 numerical, categorical, and temporal predictor features.

## 3. Dataset Summary
* **Source**: Kaggle / Global Logistics E-Commerce Dataset
* **Volume**: 51,291 records, 24 original features
* **Target Variable**: `Is_Delayed` (Binary: 0 = On-Time, 1 = Delayed)
* **Target Breakdown**: 50.16% On-Time (25,727), 49.84% Delayed (25,564)

## 4. Methodology
1. **Data Cleaning**: Removed `Postal Code` due to 80.5% missing values; removed duplicate rows; converted datetime fields.
2. **Target Derivation**: Calculated `Shipping_Days = (Ship Date - Order Date)` and mapped SLA limits per `Ship Mode`.
3. **Feature Engineering**: Extracted calendar features (`Order_Year`, `Order_Month`, `Order_Day`, `Order_DayOfWeek`, `Order_IsWeekend`); removed target leakage features (`Shipping_Days`, `Expected_Days`).
4. **Encoding**: Transformed 8 categorical variables using `LabelEncoder`.
5. **Model Building**: Trained a 100-tree `RandomForestClassifier` (`max_depth=15`) on an 80/20 stratified split (41,032 train / 10,259 test rows).
6. **Web Application**: Built a Flask backend server (`app.py`), HTML form templates (`index.html`, `result.html`), custom CSS glassmorphism styling (`style.css`), and JavaScript validation (`script.js`).

## 5. Key Results & Findings
* **Accuracy**: **71.43%** on unseen test data.
* **Recall**: **79.89%** (*Identifies ~80% of actual delayed shipments*).
* **F1-Score**: **73.60%**
* **Top Drivers**: `Order Priority` (32.49%), `Ship Mode` (11.09%), `Shipping Cost` (7.31%).

## 6. Technologies Used
* **Language**: Python 3.10+
* **Web Framework**: Flask
* **Libraries**: `pandas`, `numpy`, `matplotlib`, `scikit-learn`, `joblib`
* **Frontend**: HTML5, CSS3, JavaScript
