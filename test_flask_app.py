from app import app
import sys

def test_routes():
    client = app.test_client()
    
    print("=== TESTING FLASK ROUTES ===")
    
    # Test GET /
    res_home = client.get('/')
    print("GET / Status Code:", res_home.status_code)
    assert res_home.status_code == 200, "Home route failed"
    assert b"Flight and Shipment Delay Prediction" in res_home.data, "Home HTML branding check failed"
    print("GET / PASSED!")
    
    # Test POST /predict
    test_form_data = {
        'ship_mode': 'Standard Class',
        'segment': 'Consumer',
        'country': 'United States',
        'market': 'US',
        'region': 'East',
        'category': 'Technology',
        'sub_category': 'Accessories',
        'order_priority': 'Low',
        'order_date_str': '2024-11-25',
        'sales': '450.00',
        'quantity': '3',
        'discount': '0.10',
        'profit': '50.00',
        'shipping_cost': '35.00'
    }
    
    res_predict = client.post('/predict', data=test_form_data)
    print("POST /predict Status Code:", res_predict.status_code)
    assert res_predict.status_code == 200, "Predict route failed"
    assert b"Flight / Delivery Delay Analysis" in res_predict.data, "Result HTML check failed"
    print("POST /predict PASSED!")
    
    print("\nALL FLASK UNIT TESTS PASSED SUCCESSFULLY!")

if __name__ == "__main__":
    test_routes()
