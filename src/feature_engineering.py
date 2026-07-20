import pandas as pd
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
