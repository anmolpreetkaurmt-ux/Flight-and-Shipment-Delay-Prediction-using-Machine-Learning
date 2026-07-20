import os
import sys
import pandas as pd
import numpy as np
import joblib

# Define relative artifact paths using BASE_DIR
BASE_DIR = os.path.abspath(os.path.dirname(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "models", "random_forest_model.joblib")
ENCODERS_PATH = os.path.join(BASE_DIR, "models", "encoders.joblib")

# Load saved model and encoders
if not os.path.exists(MODEL_PATH) or not os.path.exists(ENCODERS_PATH):
    print("Error: Saved model or encoders not found! Train the model first using train_model.py.")
    sys.exit(1)

model = joblib.load(MODEL_PATH)
encoders = joblib.load(ENCODERS_PATH)

def predict_delay(
    ship_mode: str,
    segment: str,
    country: str,
    market: str,
    region: str,
    category: str,
    sub_category: str,
    sales: float,
    quantity: int,
    discount: float,
    profit: float,
    shipping_cost: float,
    order_priority: str,
    order_date_str: str
):
    """
    Accepts raw human-readable order inputs, preprocesses & encodes them,
    and returns flight/shipment delay prediction and probability.
    """
    # 1. Parse Order Date into temporal features
    order_date = pd.to_datetime(order_date_str)
    order_year = order_date.year
    order_month = order_date.month
    order_day = order_date.day
    order_dayofweek = order_date.dayofweek
    order_isweekend = 1 if order_dayofweek in [5, 6] else 0

    # 2. Safely encode raw categorical inputs using saved LabelEncoders
    encoded_inputs = {}
    raw_categories = {
        'Ship Mode': ship_mode,
        'Segment': segment,
        'Country': country,
        'Market': market,
        'Region': region,
        'Category': category,
        'Sub-Category': sub_category,
        'Order Priority': order_priority
    }

    for col_name, raw_val in raw_categories.items():
        le = encoders[col_name]
        # Handle unseen categories gracefully
        if raw_val in le.classes_:
            encoded_inputs[col_name] = le.transform([raw_val])[0]
        else:
            print(f"Warning: '{raw_val}' not recognized in '{col_name}'. Using default fallback code 0.")
            encoded_inputs[col_name] = 0

    # 3. Assemble single-row DataFrame matching model feature order
    input_data = pd.DataFrame([{
        'Ship Mode': encoded_inputs['Ship Mode'],
        'Segment': encoded_inputs['Segment'],
        'Country': encoded_inputs['Country'],
        'Market': encoded_inputs['Market'],
        'Region': encoded_inputs['Region'],
        'Category': encoded_inputs['Category'],
        'Sub-Category': encoded_inputs['Sub-Category'],
        'Sales': sales,
        'Quantity': quantity,
        'Discount': discount,
        'Profit': profit,
        'Shipping Cost': shipping_cost,
        'Order Priority': encoded_inputs['Order Priority'],
        'Order_Year': order_year,
        'Order_Month': order_month,
        'Order_Day': order_day,
        'Order_DayOfWeek': order_dayofweek,
        'Order_IsWeekend': order_isweekend
    }])

    # 4. Predict binary status and delay probability
    prediction = model.predict(input_data)[0]
    probability = model.predict_proba(input_data)[0][1]

    # 5. Format output result
    status = "DELAYED [!] " if prediction == 1 else "ON-TIME [OK]"
    
    print("\n" + "="*50)
    print("     FLIGHT / SHIPMENT DELAY PREDICTION RESULT     ")
    print("="*50)
    print(f" Order Date     : {order_date_str}")
    print(f" Ship Mode      : {ship_mode}")
    print(f" Order Priority : {order_priority}")
    print(f" Destination    : {country} ({market} - {region})")
    print(f" Product        : {category} ({sub_category})")
    print(f" Freight Cost   : ${shipping_cost:.2f}")
    print("-" * 50)
    print(f" PREDICTION RESULT : {status}")
    print(f" DELAY PROBABILITY : {probability * 100:.2f}%")
    print("="*50 + "\n")

    return {
        'prediction': int(prediction),
        'status': "Delayed" if prediction == 1 else "On-Time",
        'probability': round(probability * 100, 2)
    }

if __name__ == "__main__":
    print("=== TESTING PREDICTION SCRIPT WITH SAMPLE INPUTS ===")
    
    # Sample Case 1: Standard Class shipment during peak Q4 season
    predict_delay(
        ship_mode="Standard Class",
        segment="Consumer",
        country="United States",
        market="US",
        region="East",
        category="Technology",
        sub_category="Accessories",
        sales=450.0,
        quantity=3,
        discount=0.1,
        profit=50.0,
        shipping_cost=35.0,
        order_priority="Low",
        order_date_str="2024-11-25"
    )

    # Sample Case 2: Same Day Critical shipment
    predict_delay(
        ship_mode="Same Day",
        segment="Corporate",
        country="United States",
        market="US",
        region="East",
        category="Technology",
        sub_category="Phones",
        sales=2100.0,
        quantity=5,
        discount=0.0,
        profit=600.0,
        shipping_cost=450.0,
        order_priority="Critical",
        order_date_str="2024-05-10"
    )
