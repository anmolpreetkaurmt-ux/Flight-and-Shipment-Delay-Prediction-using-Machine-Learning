import os
import joblib
import pandas as pd
from sklearn.model_selection import train_test_split
from src.data_preprocessing import load_data, clean_data
from src.feature_engineering import engineer_features
from src.model_trainer import train_random_forest, evaluate_model

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

def main():
    print("=== STARTING FLIGHT AND SHIPMENT DELAY PREDICTION TRAINING PIPELINE ===")
    
    # Check potential relative dataset paths
    candidate_paths = [
        os.path.join(BASE_DIR, "dataset", "ECOMM DATA.xlsx"),
        os.path.join(BASE_DIR, "dataset", "ECOMM_DATA.xlsx"),
        os.path.join(BASE_DIR, "cleaned_flights.csv"),
        "cleaned_flights.csv"
    ]
    
    dataset_path = None
    for p in candidate_paths:
        if os.path.exists(p):
            dataset_path = p
            break
            
    if dataset_path is None:
        print("Error: Dataset file not found! Ensure raw data exists in dataset/ folder.")
        return
        
    print(f"1. Loading dataset from: {os.path.relpath(dataset_path, BASE_DIR)}")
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
    
    print("\n" + "="*40)
    print("      FINAL EVALUATION RESULTS      ")
    print("="*40)
    print(f" Accuracy : {metrics['accuracy']*100:.2f}%")
    print(f" Precision: {metrics['precision']*100:.2f}%")
    print(f" Recall   : {metrics['recall']*100:.2f}%")
    print(f" F1-Score : {metrics['f1_score']*100:.2f}%")
    print("="*40)
    
    print("\n7. Saving model artifacts...")
    models_dir = os.path.join(BASE_DIR, "models")
    os.makedirs(models_dir, exist_ok=True)
    joblib.dump(rf_model, os.path.join(models_dir, "random_forest_model.joblib"))
    joblib.dump(encoders, os.path.join(models_dir, "encoders.joblib"))
    print("Pipeline completed successfully! Model saved in models/")

if __name__ == "__main__":
    main()
