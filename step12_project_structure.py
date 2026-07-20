import os

base_dir = r"c:\Users\anmol\OneDrive\Desktop\internship\project_internship2"

# 1. Create directory structure
dirs = [
    os.path.join(base_dir, "dataset"),
    os.path.join(base_dir, "models"),
    os.path.join(base_dir, "images"),
    os.path.join(base_dir, "src")
]

for d in dirs:
    os.makedirs(d, exist_ok=True)
    print(f"Created directory: {d}")

# 2. Write src/__init__.py
with open(os.path.join(base_dir, "src", "__init__.py"), "w", encoding="utf-8") as f:
    f.write("# Initialize src module\n")

# 3. Write src/data_preprocessing.py
src_data_prep = """import pandas as pd

def load_data(filepath: str) -> pd.DataFrame:
    '''Load dataset from Excel or CSV file.'''
    if filepath.endswith('.xlsx'):
        return pd.read_excel(filepath)
    return pd.read_csv(filepath)

def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    '''Clean dataset, handle missing values, duplicates, and compute SLA target.'''
    df_clean = df.copy()
    
    # Drop Postal Code if present due to ~80% missing values
    if 'Postal Code' in df_clean.columns:
        df_clean = df_clean.drop(columns=['Postal Code'])
        
    # Drop duplicate rows
    df_clean = df_clean.drop_duplicates()
    
    # Datetime conversion
    df_clean['Order Date'] = pd.to_datetime(df_clean['Order Date'])
    df_clean['Ship Date'] = pd.to_datetime(df_clean['Ship Date'])
    
    # Calculate actual shipping days
    df_clean['Shipping_Days'] = (df_clean['Ship Date'] - df_clean['Order Date']).dt.days
    
    # Calculate calendar date features
    df_clean['Order_Year'] = df_clean['Order Date'].dt.year
    df_clean['Order_Month'] = df_clean['Order Date'].dt.month
    df_clean['Order_Day'] = df_clean['Order Date'].dt.day
    df_clean['Order_DayOfWeek'] = df_clean['Order Date'].dt.dayofweek
    df_clean['Order_IsWeekend'] = df_clean['Order_DayOfWeek'].isin([5, 6]).astype(int)
    
    # Map SLA expected shipping days
    sla_map = {
        'Same Day': 0,
        'First Class': 2,
        'Second Class': 3,
        'Standard Class': 4
    }
    df_clean['Expected_Days'] = df_clean['Ship Mode'].map(sla_map)
    
    # Create target variable Is_Delayed
    df_clean['Is_Delayed'] = (df_clean['Shipping_Days'] > df_clean['Expected_Days']).astype(int)
    
    return df_clean
"""

with open(os.path.join(base_dir, "src", "data_preprocessing.py"), "w", encoding="utf-8") as f:
    f.write(src_data_prep)

# 4. Write src/feature_engineering.py
src_feat_eng = """import pandas as pd
from sklearn.preprocessing import LabelEncoder

def engineer_features(df: pd.DataFrame):
    '''Drop leakage/identifier columns and encode categorical variables.'''
    df_ml = df.copy()
    
    columns_to_drop = [
        'Row ID', 'Order ID', 'Customer ID', 'Customer Name', 
        'Product ID', 'Product Name', 'City', 'State', 
        'Order Date', 'Ship Date', 'Shipping_Days', 'Expected_Days'
    ]
    
    existing_drops = [c for c in columns_to_drop if c in df_ml.columns]
    df_ml = df_ml.drop(columns=existing_drops)
    
    categorical_cols = [
        'Ship Mode', 'Segment', 'Country', 'Market', 
        'Region', 'Category', 'Sub-Category', 'Order Priority'
    ]
    
    encoders = {}
    for col in categorical_cols:
        if col in df_ml.columns:
            le = LabelEncoder()
            df_ml[col] = le.fit_transform(df_ml[col].astype(str))
            encoders[col] = le
            
    return df_ml, encoders
"""

with open(os.path.join(base_dir, "src", "feature_engineering.py"), "w", encoding="utf-8") as f:
    f.write(src_feat_eng)

# 5. Write src/model_trainer.py
src_model_trainer = """import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

def train_random_forest(X_train, y_train, n_estimators=100, max_depth=15, random_state=42):
    '''Train Random Forest Classifier model.'''
    rf = RandomForestClassifier(
        n_estimators=n_estimators,
        max_depth=max_depth,
        min_samples_split=5,
        random_state=random_state,
        n_jobs=-1
    )
    rf.fit(X_train, y_train)
    return rf

def evaluate_model(model, X_test, y_test):
    '''Evaluate model performance and return metric dictionary.'''
    y_pred = model.predict(X_test)
    metrics = {
        'accuracy': accuracy_score(y_test, y_pred),
        'precision': precision_score(y_test, y_pred),
        'recall': recall_score(y_test, y_pred),
        'f1_score': f1_score(y_test, y_pred)
    }
    return metrics, y_pred
"""

with open(os.path.join(base_dir, "src", "model_trainer.py"), "w", encoding="utf-8") as f:
    f.write(src_model_trainer)

# 6. Write train_model.py
train_model_code = '''import os
import joblib
import pandas as pd
from sklearn.model_selection import train_test_split
from src.data_preprocessing import load_data, clean_data
from src.feature_engineering import engineer_features
from src.model_trainer import train_random_forest, evaluate_model

def main():
    print("=== STARTING FLIGHT DELAY PREDICTION TRAINING PIPELINE ===")
    
    dataset_path = r"C:\\Users\\anmol\\OneDrive\\Desktop\\internship\\ECOMM DATA.xlsx"
    if not os.path.exists(dataset_path):
        dataset_path = "cleaned_flights.csv"
        
    print(f"1. Loading dataset from: {dataset_path}")
    raw_df = load_data(dataset_path)
    
    print("2. Cleaning data & extracting target variable...")
    cleaned_df = clean_data(raw_df)
    
    print("3. Feature engineering & categorical encoding...")
    ml_df, encoders = engineer_features(cleaned_df)
    
    X = ml_df.drop(columns=['Is_Delayed'])
    y = ml_df['Is_Delayed']
    
    print("4. Splitting train and test sets (80/20)...")
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.20, random_state=42, stratify=y
    )
    
    print("5. Training Random Forest Classifier...")
    rf_model = train_random_forest(X_train, y_train)
    
    print("6. Evaluating model performance...")
    metrics, _ = evaluate_model(rf_model, X_test, y_test)
    
    print("\\n" + "="*40)
    print("      FINAL EVALUATION RESULTS      ")
    print("="*40)
    print(f" Accuracy : {metrics['accuracy']*100:.2f}%")
    print(f" Precision: {metrics['precision']*100:.2f}%")
    print(f" Recall   : {metrics['recall']*100:.2f}%")
    print(f" F1-Score : {metrics['f1_score']*100:.2f}%")
    print("="*40)
    
    print("\\n7. Saving model artifacts...")
    os.makedirs("models", exist_ok=True)
    joblib.dump(rf_model, "models/random_forest_model.joblib")
    joblib.dump(encoders, "models/encoders.joblib")
    print("Pipeline completed successfully! Model saved in models/")

if __name__ == "__main__":
    main()
'''

with open(os.path.join(base_dir, "train_model.py"), "w", encoding="utf-8") as f:
    f.write(train_model_code)

# 7. Write requirements.txt
req_content = """pandas>=2.0.0
numpy>=1.24.0
matplotlib>=3.7.0
scikit-learn>=1.2.0
joblib>=1.3.0
openpyxl>=3.1.0
"""

with open(os.path.join(base_dir, "requirements.txt"), "w", encoding="utf-8") as f:
    f.write(req_content)

print("\nProject structure and modular codebase set up successfully!")
