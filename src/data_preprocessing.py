import pandas as pd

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
