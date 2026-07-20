# Flight and Shipment Delay Prediction using Machine Learning

An end-to-end, internship-ready Machine Learning and Web Application project that predicts flight and shipment delivery delays using a **Random Forest Classifier** and a **Flask** web interface.

---

## 📌 Project Overview

Predicting logistics and flight schedule delays allows supply chain managers and airline operations to identify high-risk delays prior to departure or dispatch. 

This project implements a complete, portfolio-ready Machine Learning workflow on a dataset of **51,291 order records**. The trained **Random Forest Classifier** achieves an overall **Accuracy of 71.43%** and a **Recall of 79.89%** on unseen test data, catching approximately 8 out of every 10 delayed orders.

The project features a modular Python backend package, automated model training pipelines, a standalone command-line prediction script, and a responsive **Flask Web Application** with custom CSS dark glassmorphic styling and client-side JavaScript form validation.

---

## ✨ Key Features

* **End-to-End ML Pipeline**: Covers data cleaning, SLA target creation, feature engineering, train-test splitting, model training, evaluation, and serialization.
* **Balanced Classification**: Analyzes 51,291 records with a balanced target distribution (50.16% On-Time vs. 49.84% Delayed).
* **Random Forest Classifier**: Ensemble model of 100 decision trees (`max_depth=15`) optimized for mixed numerical, categorical, and temporal tabular data.
* **High Recall (79.89%)**: Prioritizes catching actual delayed shipments to minimize unnotified delays.
* **Matplotlib Visualizations**: Includes 9 Matplotlib charts for Exploratory Data Analysis (EDA), Confusion Matrix, ROC Curve, and Feature Importance ranking.
* **Model Persistence**: Serializes trained models and fitted `LabelEncoder` transformers using `Joblib`.
* **Flask Web Interface**: Interactive web application featuring HTML5 form controls, custom CSS glassmorphic cards, loading overlays, and dynamic prediction result pages.
* **Input Validation & Error Handling**: Includes client-side JavaScript form validation and custom Flask error pages (`error.html`).

---

## 📁 Repository Structure

```text
Flight_and_Shipment_Delay_Prediction/
│
├── dataset/                         # Raw dataset storage
│   └── ECOMM DATA.xlsx
│
├── images/                          # Matplotlib visualizations (PNG)
│   ├── 1_histogram_shipping_days.png
│   ├── 2_barchart_delay_by_shipmode.png
│   ├── 3_scatterplot_cost_vs_sales.png
│   ├── 4_linechart_monthly_trend.png
│   ├── 5_boxplot_shipping_cost.png
│   ├── 6_piechart_target_distribution.png
│   ├── 7_confusion_matrix.png
│   ├── 8_roc_curve.png
│   └── 9_feature_importance.png
│
├── models/                          # Serialized model artifacts (.joblib)
│   ├── random_forest_model.joblib
│   └── encoders.joblib
│
├── src/                             # Modular Python backend package
│   ├── __init__.py
│   ├── data_preprocessing.py        # Data loading, cleaning & SLA target creation
│   ├── feature_engineering.py       # Feature dropping & LabelEncoder fitting
│   └── model_trainer.py             # Random Forest training & evaluation
│
├── static/                          # Web frontend static assets
│   ├── css/
│   │   └── style.css                # Custom dark glassmorphic CSS styling
│   ├── js/
│   │   └── script.js                # Client-side form validation
│   └── images/
│
├── templates/                       # Jinja2 HTML Templates
│   ├── index.html                   # Home page & prediction form
│   ├── result.html                  # Prediction results & confidence score page
│   └── error.html                   # User-friendly error handler page
│
├── app.py                           # Flask web server controller
├── train_model.py                   # Automated training pipeline script
├── predict.py                       # Standalone CLI prediction script
├── test_flask_app.py                # Automated Flask test suite
├── requirements.txt                 # Project library dependencies
├── .gitignore                       # Git ignore rules
└── README.md                        # Project documentation
```

---

## 📊 Dataset & Preprocessing

* **Dataset Size**: 51,291 rows × 24 initial columns.
* **Target Variable (`Is_Delayed`)**: Derived by calculating actual transit days `Shipping_Days = (Ship Date - Order Date)` and comparing against Service Level Agreements (SLAs) per shipment mode:
  * `Same Day`: Expected 0 days
  * `First Class`: Expected 2 days
  * `Second Class`: Expected 3 days
  * `Standard Class`: Expected 4 days
* **Target Class Breakdown**:
  * **On-Time (`0`)**: 25,727 orders (50.16%)
  * **Delayed (`1`)**: 25,564 orders (49.84%)
* **Data Cleaning**:
  * Removed `Postal Code` column due to 80.5% missing values.
  * Removed exact duplicate rows.
  * Extracted 5 temporal features (`Order_Year`, `Order_Month`, `Order_Day`, `Order_DayOfWeek`, `Order_IsWeekend`).
  * Dropped target-leakage features (`Shipping_Days`, `Expected_Days`) and unique string IDs (`Order ID`, `Customer ID`, `Product ID`, `Row ID`).
  * Encoded 8 categorical variables using Scikit-Learn `LabelEncoder`.

---

## ⚙️ Machine Learning Workflow

```text
Raw Data (Excel/CSV)
  │
  ▼
Data Cleaning & SLA Target Mapping (src/data_preprocessing.py)
  │
  ▼
Feature Engineering & Label Encoding (src/feature_engineering.py)
  │
  ▼
Stratified 80/20 Train-Test Split (41,032 Train / 10,259 Test)
  │
  ▼
Random Forest Classifier Training (src/model_trainer.py)
  │
  ▼
Model Evaluation & Feature Importance Analysis
  │
  ▼
Artifact Serialization (models/*.joblib)
  │
  ▼
Flask Web App & CLI Inference (app.py & predict.py)
```

---

## 📈 Model Performance & Results

The model was evaluated on **10,259 unseen testing records**:

| Metric | Score | Explanation |
|---|---|---|
| **Accuracy** | **71.43%** | Overall correct predictions on unseen test data. |
| **Precision** | **68.22%** | Proportion of flagged delay alerts that were actually delayed. |
| **Recall (Sensitivity)** | **79.89%** | **Identifies ~80% of all delayed shipments prior to dispatch.** |
| **F1-Score** | **73.60%** | Harmonic mean balancing Precision and Recall. |

### Confusion Matrix Breakdown

* **True Negatives (TN - Correct On-Time)**: 3,247
* **False Positives (FP - False Delay Alarms)**: 1,899
* **False Negatives (FN - Missed Delays)**: 1,033
* **True Positives (TP - Correctly Caught Delays)**: 4,080

### Feature Importance Ranking

1. **`Order Priority`** (**32.49%**): Warehouse handling priority (`Critical`, `High`, `Medium`, `Low`).
2. **`Ship Mode`** (**11.09%**): Delivery SLA tier constraint.
3. **`Shipping Cost`** (**7.31%**): Freight weight and transit fee indicator.
4. **`Sales`** (**6.73%**): Transaction size and volume.
5. **`Profit`** (**6.51%**): Financial margin indicator.
6. **`Order_Day`** (**5.72%**) & **`Country`** (**4.55%**): Monthly backlogs and international destination.

---

## 💻 Flask Web Application Architecture

The web application provides an intuitive interface for users to enter flight/shipment parameters and receive delay predictions.

* **`app.py`**: Initializes the Flask server, loads `.joblib` model artifacts, parses user inputs, extracts date components, performs LabelEncoding, and renders templates.
* **`templates/index.html`**: Contains the primary landing section and a responsive 14-field form supporting text, select dropdowns, number inputs, and date pickers.
* **`templates/result.html`**: Renders prediction badges (`🚨 FLIGHT / SHIPMENT DELAYED` or `✅ ON-TIME`), calculated confidence percentage score, and an input recap table.
* **`templates/error.html`**: Catches missing input parameters or invalid entries without exposing raw Python tracebacks.
* **`static/css/style.css`**: Custom CSS styling featuring dark themes, glassmorphism cards, responsive flex/grid layouts, and button hover states.
* **`static/js/script.js`**: Handles client-side validation (checking empty fields and non-negative numbers) and displays a loading overlay during inference.

---

## 🛠️ Technologies Used

* **Programming Language**: Python 3.10+
* **Backend Web Framework**: Flask 2.0+
* **Data Manipulation**: Pandas, NumPy
* **Machine Learning**: Scikit-Learn (Random Forest, LabelEncoder, metrics)
* **Model Serialization**: Joblib
* **Data Visualization**: Matplotlib
* **Frontend UI**: HTML5, CSS3 (Vanilla Dark/Glassmorphic), JavaScript (Vanilla)

---

## 💻 Installation & How to Run

### 1. Clone the Repository & Install Dependencies
```bash
git clone https://github.com/yourusername/Flight_and_Shipment_Delay_Prediction.git
cd Flight_and_Shipment_Delay_Prediction

pip install -r requirements.txt
```

### 2. Run the Model Training Pipeline
To retrain the model and regenerate saved `.joblib` artifacts:
```bash
python train_model.py
```

### 3. Run Standalone CLI Prediction Script
To test single-sample inference via command line:
```bash
python predict.py
```

### 4. Run Flask Test Suite
To verify web server routes:
```bash
python test_flask_app.py
```

### 5. Launch the Flask Web Application (Local Development)
```bash
python app.py
```
Open your web browser and navigate to:
👉 **`http://127.0.0.1:5000`**

---

## 🚀 Deployment on Render (Production WSGI Server)

This repository is pre-configured for seamless 1-click deployment on [Render](https://render.com/).

### Render Web Service Settings:
* **Environment**: `Python 3`
* **Build Command**: `pip install -r requirements.txt`
* **Start Command**: `gunicorn app:app`
* **Health Check Path**: `/health`

### Render Deployment Steps:
1. Push your repository to GitHub.
2. Log into [Render Dashboard](https://dashboard.render.com/) and click **New +** -> **Web Service**.
3. Connect your GitHub repository `Flight_and_Shipment_Delay_Prediction`.
4. Render automatically reads `Procfile` (`web: gunicorn app:app`) and `runtime.txt` (`python-3.10.12`).
5. Set environment variables under **Environment**:
   * `PORT`: `10000` (Render defaults to 10000)
   * `FLASK_ENV`: `production`
6. Click **Create Web Service**. Your application will be live in 2-3 minutes!

---

## 💡 Skills Demonstrated

* **Data Wrangling & Feature Engineering**: Datetime feature extraction, target leakage prevention, missing value imputation, and categorical encoding.
* **Supervised Machine Learning**: Model training, hyperparameter configuration (`n_estimators`, `max_depth`), stratified train-test splitting, and feature importance analysis.
* **Model Evaluation**: Interpreting Accuracy, Precision, Recall, F1-Score, Confusion Matrix, and ROC Curves.
* **Full-Stack Integration**: Connecting Python Machine Learning models with a Flask web server and HTML/CSS web frontend.
* **Modular Software Design**: Packaging clean, reusable helper functions under a modular `src/` directory.

---

## 🔮 Future Improvements

While the current implementation is complete and portfolio-ready, potential future enhancements include:
* **Hyperparameter Tuning**: Implementing `GridSearchCV` or `RandomizedSearchCV` to optimize tree depth and leaf parameters.
* **Model Exploration**: Comparing Random Forest against additional algorithms like Gradient Boosting (`XGBoost` or `LightGBM`).
* **Containerization**: Adding a `Dockerfile` to package the Flask web application for containerized deployment.
* **Database Integration**: Connecting a SQL database (e.g., SQLite or PostgreSQL) to log past prediction queries and user history.

---

## 📄 License

This project is open-source and available under the [MIT License](LICENSE).
