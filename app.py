import os
import sys
import socket
import logging
import traceback
import pandas as pd
import numpy as np
import joblib
from flask import Flask, render_template, request, redirect, url_for, jsonify

# -----------------------------------------------------------------------------
# 1. Configure Detailed Logging
# -----------------------------------------------------------------------------
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(message)s',
    handlers=[logging.StreamHandler(sys.stdout)]
)
logger = logging.getLogger("FlightAndShipmentDelayApp")

logger.info("Initializing Flight and Shipment Delay Prediction Flask Application...")

# -----------------------------------------------------------------------------
# 2. Initialize Flask Application & Template Paths
# -----------------------------------------------------------------------------
BASE_DIR = os.path.abspath(os.path.dirname(__file__))
TEMPLATE_DIR = os.path.join(BASE_DIR, "templates")
STATIC_DIR = os.path.join(BASE_DIR, "static")

app = Flask(
    __name__,
    template_folder=TEMPLATE_DIR,
    static_folder=STATIC_DIR
)

# Configure Flask app settings
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'flight_and_shipment_delay_secret_key_2026')
app.config['JSON_SORT_KEYS'] = False
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16 MB max payload limit

# -----------------------------------------------------------------------------
# 3. Security Headers Middleware
# -----------------------------------------------------------------------------
@app.after_request
def add_security_headers(response):
    response.headers['X-Content-Type-Options'] = 'nosniff'
    response.headers['X-Frame-Options'] = 'SAMEORIGIN'
    response.headers['X-XSS-Protection'] = '1; mode=block'
    return response

# -----------------------------------------------------------------------------
# 4. Model Artifact Paths & Global Variables
# -----------------------------------------------------------------------------
MODEL_PATH = os.path.join(BASE_DIR, "models", "random_forest_model.joblib")
ENCODERS_PATH = os.path.join(BASE_DIR, "models", "encoders.joblib")

model = None
encoders = None

def load_artifacts():
    """Load binary Random Forest model and LabelEncoders from disk."""
    global model, encoders
    logger.info(f"Checking model artifact at: {MODEL_PATH}")
    logger.info(f"Checking encoders artifact at: {ENCODERS_PATH}")

    if not os.path.exists(MODEL_PATH):
        logger.error(f"CRITICAL ERROR: Model file missing at {MODEL_PATH}")
        return False

    if not os.path.exists(ENCODERS_PATH):
        logger.error(f"CRITICAL ERROR: Encoders file missing at {ENCODERS_PATH}")
        return False

    try:
        logger.info("Loading Random Forest model into memory...")
        model = joblib.load(MODEL_PATH)
        logger.info(f"Model loaded successfully! Type: {type(model)}")

        logger.info("Loading LabelEncoders into memory...")
        encoders = joblib.load(ENCODERS_PATH)
        logger.info(f"Encoders loaded successfully! Features: {list(encoders.keys())}")
        return True
    except Exception as e:
        logger.error(f"CRITICAL ERROR loading model artifacts: {e}")
        traceback.print_exc()
        return False

# Execute artifact loading
artifacts_loaded = load_artifacts()

# -----------------------------------------------------------------------------
# 5. Helper Function: Port Availability Check
# -----------------------------------------------------------------------------
def find_available_port(preferred_port=5000, host='0.0.0.0'):
    """Check if preferred_port is available. If occupied, find an open port."""
    for port in [preferred_port, 5001, 8080, 8000]:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            result = sock.connect_ex(('127.0.0.1', port))
            if result != 0:  # Port is free
                return port
    return preferred_port

# -----------------------------------------------------------------------------
# 6. Flask Routes
# -----------------------------------------------------------------------------
@app.route('/', methods=['GET'])
def home():
    """Render Home Page Landing and Prediction Form."""
    logger.info("Handling GET / request")
    return render_template('index.html')


@app.route('/health', methods=['GET'])
def health_check():
    """System health check endpoint for deployment monitoring."""
    return jsonify({
        "status": "online",
        "artifacts_loaded": model is not None and encoders is not None,
        "model_type": str(type(model)) if model else None
    })


@app.route('/predict', methods=['POST'])
def predict():
    """Process user form submission, execute ML inference, and render result.html."""
    logger.info("Handling POST /predict request")

    if model is None or encoders is None:
        logger.error("Prediction attempted but ML model or encoders are not loaded!")
        return render_template(
            'error.html',
            error_message="Machine Learning Model artifacts are not loaded. Please ensure train_model.py has been executed."
        )

    try:
        # Extract form inputs
        ship_mode = request.form.get('ship_mode', 'Standard Class')
        segment = request.form.get('segment', 'Consumer')
        country = request.form.get('country', 'United States')
        market = request.form.get('market', 'US')
        region = request.form.get('region', 'East')
        category = request.form.get('category', 'Technology')
        sub_category = request.form.get('sub_category', 'Accessories')
        order_priority = request.form.get('order_priority', 'Medium')
        order_date_str = request.form.get('order_date_str', '2024-11-25')

        sales = float(request.form.get('sales', 450.0))
        quantity = int(request.form.get('quantity', 3))
        discount = float(request.form.get('discount', 0.1))
        profit = float(request.form.get('profit', 50.0))
        shipping_cost = float(request.form.get('shipping_cost', 35.0))

        logger.info(f"Raw Input -> Date: {order_date_str}, Mode: {ship_mode}, Priority: {order_priority}, Cost: ${shipping_cost}")

        # Parse Order Date into calendar features
        order_date = pd.to_datetime(order_date_str)
        order_year = order_date.year
        order_month = order_date.month
        order_day = order_date.day
        order_dayofweek = order_date.dayofweek
        order_isweekend = 1 if order_dayofweek in [5, 6] else 0

        # Encode categorical variables using LabelEncoders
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

        encoded_inputs = {}
        for col_name, raw_val in raw_categories.items():
            le = encoders[col_name]
            if raw_val in le.classes_:
                encoded_inputs[col_name] = int(le.transform([raw_val])[0])
            else:
                logger.warning(f"Unseen label '{raw_val}' in feature '{col_name}'. Defaulting to index 0.")
                encoded_inputs[col_name] = 0

        # Assemble 18-feature input DataFrame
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

        # Predict target class and probability
        prediction = int(model.predict(input_data)[0])
        probability = float(model.predict_proba(input_data)[0][1] * 100)

        logger.info(f"Prediction Output -> Class: {prediction} ({'Delayed' if prediction==1 else 'On-Time'}), Probability: {probability:.2f}%")

        user_inputs_recap = {
            'order_date_str': order_date_str,
            'ship_mode': ship_mode,
            'order_priority': order_priority,
            'country': country,
            'market': market,
            'region': region,
            'category': category,
            'sub_category': sub_category,
            'sales': sales,
            'shipping_cost': shipping_cost
        }

        return render_template(
            'result.html',
            prediction=prediction,
            probability=f"{probability:.2f}",
            inputs=user_inputs_recap
        )

    except Exception as e:
        logger.error(f"Exception during prediction: {e}")
        traceback.print_exc()
        return render_template('error.html', error_message=f"An unexpected error occurred during prediction: {str(e)}")

# -----------------------------------------------------------------------------
# 7. Error Handlers
# -----------------------------------------------------------------------------
@app.errorhandler(404)
def page_not_found(e):
    logger.warning(f"404 Error: {request.url}")
    return render_template('error.html', error_message="Page Not Found (404). Please verify the requested URL."), 404


@app.errorhandler(500)
def internal_server_error(e):
    logger.error(f"500 Internal Error: {e}")
    return render_template('error.html', error_message="Internal Server Error (500). Please try again."), 500

# -----------------------------------------------------------------------------
# 8. Main Execution Block
# -----------------------------------------------------------------------------
if __name__ == '__main__':
    # Determine PORT from environment variables (Render sets PORT dynamically)
    env_port = os.environ.get('PORT')
    if env_port and env_port.isdigit():
        PORT = int(env_port)
    else:
        PORT = find_available_port(preferred_port=5000)

    HOST = os.environ.get('HOST', '0.0.0.0')

    logger.info("=" * 60)
    logger.info(" FLIGHT AND SHIPMENT DELAY PREDICTION FLASK WEB SERVER ")
    logger.info("=" * 60)
    logger.info(f" Host: {HOST}")
    logger.info(f" Port: {PORT}")
    logger.info(f" Access URL (Local):     http://127.0.0.1:{PORT}")
    logger.info(f" Access URL (Localhost): http://localhost:{PORT}")
    logger.info("=" * 60)

    try:
        app.run(
            host=HOST,
            port=PORT,
            debug=False,
            use_reloader=False
        )
    except Exception as server_error:
        logger.critical(f"FATAL ERROR starting Flask web server: {server_error}")
        traceback.print_exc()
