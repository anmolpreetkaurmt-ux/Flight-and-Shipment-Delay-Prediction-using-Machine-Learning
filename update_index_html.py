import joblib

encoders = joblib.load(r"c:\Users\anmol\OneDrive\Desktop\internship\project_internship2\models\encoders.joblib")
countries = sorted(list(encoders['Country'].classes_))

# Generate HTML options for countries
country_options = []
for c in countries:
    selected = ' selected' if c == 'United States' else ''
    country_options.append(f'                            <option value="{c}"{selected}>{c}</option>')

country_options_html = '\n'.join(country_options)

index_html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Flight Delay Prediction using Machine Learning</title>
    
    <!-- Google Fonts: Inter -->
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">
    
    <!-- Flatpickr Datepicker CSS (Dark Theme) -->
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/flatpickr/dist/flatpickr.min.css">
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/flatpickr/dist/themes/dark.css">
    
    <!-- Choices.js Searchable Dropdown CSS -->
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/choices.js/public/assets/styles/choices.min.css">

    <!-- Custom CSS -->
    <link rel="stylesheet" href="{{{{ url_for('static', filename='css/style.css') }}}}">
</head>
<body>

    <!-- Header Navigation -->
    <header class="header">
        <div class="nav-container">
            <a href="/" class="brand-logo" aria-label="Flight Delay Prediction Homepage">
                ✈️ <span>Flight Delay Prediction</span>
            </a>
            <div class="hero-badge">Machine Learning Web Interface</div>
        </div>
    </header>

    <!-- Hero Section -->
    <section class="hero">
        <div class="hero-badge-tag">RANDOM FOREST CLASSIFIER</div>
        <h1>Flight Delay Prediction <span>using Machine Learning</span></h1>
        <p>Enter order, destination, product, and freight details below to predict delivery delay risk using our trained Random Forest model.</p>
    </section>

    <!-- Main Container -->
    <main class="main-container">
        <form id="predictionForm" action="/predict" method="POST" class="form-wrapper" novalidate>
            
            <!-- SECTION 1: ORDER INFORMATION -->
            <div class="glass-card form-section">
                <div class="section-header">
                    <div class="section-icon">📅</div>
                    <div>
                        <h2 class="section-title">Order Information</h2>
                        <p class="section-desc">Order schedule date, shipment service tier, and handling priority.</p>
                    </div>
                </div>

                <div class="form-grid">
                    <!-- 1. Order Date -->
                    <div class="form-group">
                        <label for="order_date_str">Order Date <span class="required-star">*</span></label>
                        <div class="input-icon-wrapper">
                            <input type="text" id="order_date_str" name="order_date_str" class="form-control date-picker" value="2024-11-25" placeholder="Select Order Date" required aria-required="true">
                            <span class="input-icon">📅</span>
                        </div>
                        <span class="field-hint">Click to open calendar (YYYY-MM-DD)</span>
                    </div>

                    <!-- 2. Ship Mode -->
                    <div class="form-group">
                        <label for="ship_mode">Shipment Service Tier <span class="required-star">*</span></label>
                        <select id="ship_mode" name="ship_mode" class="form-control custom-select" required aria-required="true">
                            <option value="Standard Class" selected>Standard Class (4 Days SLA)</option>
                            <option value="Second Class">Second Class (3 Days SLA)</option>
                            <option value="First Class">First Class (2 Days SLA)</option>
                            <option value="Same Day">Same Day (0 Days SLA)</option>
                        </select>
                    </div>

                    <!-- 3. Order Priority -->
                    <div class="form-group">
                        <label for="order_priority">Order Priority <span class="required-star">*</span></label>
                        <select id="order_priority" name="order_priority" class="form-control custom-select" required aria-required="true">
                            <option value="Low">Low Priority</option>
                            <option value="Medium" selected>Medium Priority</option>
                            <option value="High">High Priority</option>
                            <option value="Critical">Critical Priority</option>
                        </select>
                    </div>
                </div>
            </div>

            <!-- SECTION 2: CUSTOMER & GEOGRAPHIC INFORMATION -->
            <div class="glass-card form-section">
                <div class="section-header">
                    <div class="section-icon">🌍</div>
                    <div>
                        <h2 class="section-title">Customer & Destination Details</h2>
                        <p class="section-desc">Destination country, regional market, and customer segment.</p>
                    </div>
                </div>

                <div class="form-grid">
                    <!-- 4. Country (Searchable Dropdown) -->
                    <div class="form-group full-width-sm">
                        <label for="country">Destination Country <span class="required-star">*</span> <span class="hint-tag">(Searchable)</span></label>
                        <select id="country" name="country" class="form-control searchable-select" required aria-required="true">
{country_options_html}
                        </select>
                    </div>

                    <!-- 5. Market -->
                    <div class="form-group">
                        <label for="market">Global Market Region <span class="required-star">*</span></label>
                        <select id="market" name="market" class="form-control custom-select" required aria-required="true">
                            <option value="US" selected>US (United States)</option>
                            <option value="APAC">APAC (Asia-Pacific)</option>
                            <option value="EU">EU (Europe)</option>
                            <option value="LATAM">LATAM (Latin America)</option>
                            <option value="EMEA">EMEA (Middle East & Africa)</option>
                            <option value="Africa">Africa</option>
                            <option value="Canada">Canada</option>
                        </select>
                    </div>

                    <!-- 6. Region -->
                    <div class="form-group">
                        <label for="region">Geographic Sub-Region <span class="required-star">*</span></label>
                        <select id="region" name="region" class="form-control custom-select" required aria-required="true">
                            <option value="East" selected>East</option>
                            <option value="West">West</option>
                            <option value="Central">Central</option>
                            <option value="South">South</option>
                            <option value="North">North</option>
                            <option value="Oceania">Oceania</option>
                            <option value="Southeast Asia">Southeast Asia</option>
                            <option value="North Asia">North Asia</option>
                            <option value="Central Asia">Central Asia</option>
                            <option value="Caribbean">Caribbean</option>
                            <option value="Canada">Canada</option>
                            <option value="EMEA">EMEA</option>
                            <option value="Africa">Africa</option>
                        </select>
                    </div>

                    <!-- 7. Segment -->
                    <div class="form-group">
                        <label for="segment">Customer Segment <span class="required-star">*</span></label>
                        <select id="segment" name="segment" class="form-control custom-select" required aria-required="true">
                            <option value="Consumer" selected>Consumer</option>
                            <option value="Corporate">Corporate</option>
                            <option value="Home Office">Home Office</option>
                        </select>
                    </div>
                </div>
            </div>

            <!-- SECTION 3: PRODUCT CLASSIFICATION -->
            <div class="glass-card form-section">
                <div class="section-header">
                    <div class="section-icon">📦</div>
                    <div>
                        <h2 class="section-title">Product Classification</h2>
                        <p class="section-desc">Primary product category and detailed sub-category classification.</p>
                    </div>
                </div>

                <div class="form-grid">
                    <!-- 8. Category -->
                    <div class="form-group">
                        <label for="category">Product Category <span class="required-star">*</span></label>
                        <select id="category" name="category" class="form-control custom-select" required aria-required="true">
                            <option value="Technology" selected>Technology</option>
                            <option value="Furniture">Furniture</option>
                            <option value="Office Supplies">Office Supplies</option>
                        </select>
                    </div>

                    <!-- 9. Sub-Category -->
                    <div class="form-group">
                        <label for="sub_category">Sub-Category <span class="required-star">*</span></label>
                        <select id="sub_category" name="sub_category" class="form-control custom-select" required aria-required="true">
                            <option value="Accessories" selected>Accessories</option>
                            <option value="Phones">Phones</option>
                            <option value="Chairs">Chairs</option>
                            <option value="Binders">Binders</option>
                            <option value="Storage">Storage</option>
                            <option value="Furnishings">Furnishings</option>
                            <option value="Paper">Paper</option>
                            <option value="Supplies">Supplies</option>
                            <option value="Art">Art</option>
                            <option value="Envelopes">Envelopes</option>
                            <option value="Fasteners">Fasteners</option>
                            <option value="Labels">Labels</option>
                            <option value="Machines">Machines</option>
                            <option value="Copiers">Copiers</option>
                            <option value="Bookcases">Bookcases</option>
                            <option value="Appliances">Appliances</option>
                            <option value="Tables">Tables</option>
                        </select>
                    </div>
                </div>
            </div>

            <!-- SECTION 4: FINANCIAL METRICS -->
            <div class="glass-card form-section">
                <div class="section-header">
                    <div class="section-icon">💰</div>
                    <div>
                        <h2 class="section-title">Financial Metrics</h2>
                        <p class="section-desc">Transaction amount, quantity, profit margin, and freight cost.</p>
                    </div>
                </div>

                <div class="form-grid">
                    <!-- 10. Sales -->
                    <div class="form-group">
                        <label for="sales">Sales Amount <span class="required-star">*</span> <span class="unit">($ USD)</span></label>
                        <div class="input-icon-wrapper">
                            <input type="number" step="0.01" id="sales" name="sales" class="form-control" value="450.00" min="0" placeholder="e.g. 450.00" required aria-required="true">
                            <span class="input-icon">$</span>
                        </div>
                    </div>

                    <!-- 11. Quantity -->
                    <div class="form-group">
                        <label for="quantity">Item Quantity <span class="required-star">*</span> <span class="unit">(Units)</span></label>
                        <div class="input-icon-wrapper">
                            <input type="number" id="quantity" name="quantity" class="form-control" value="3" min="1" placeholder="e.g. 3" required aria-required="true">
                            <span class="input-icon">#</span>
                        </div>
                    </div>

                    <!-- 12. Discount -->
                    <div class="form-group">
                        <label for="discount">Discount Rate <span class="required-star">*</span> <span class="unit">(0.0 to 0.8)</span></label>
                        <div class="input-icon-wrapper">
                            <input type="number" step="0.01" id="discount" name="discount" class="form-control" value="0.10" min="0" max="0.8" placeholder="e.g. 0.10" required aria-required="true">
                            <span class="input-icon">%</span>
                        </div>
                    </div>

                    <!-- 13. Profit -->
                    <div class="form-group">
                        <label for="profit">Expected Profit <span class="required-star">*</span> <span class="unit">($ USD)</span></label>
                        <div class="input-icon-wrapper">
                            <input type="number" step="0.01" id="profit" name="profit" class="form-control" value="50.00" placeholder="e.g. 50.00" required aria-required="true">
                            <span class="input-icon">$</span>
                        </div>
                    </div>

                    <!-- 14. Shipping Cost -->
                    <div class="form-group full-width-sm">
                        <label for="shipping_cost">Freight Shipping Cost <span class="required-star">*</span> <span class="unit">($ USD)</span></label>
                        <div class="input-icon-wrapper">
                            <input type="number" step="0.01" id="shipping_cost" name="shipping_cost" class="form-control" value="35.00" min="0" placeholder="e.g. 35.00" required aria-required="true">
                            <span class="input-icon">🚚</span>
                        </div>
                    </div>
                </div>
            </div>

            <!-- Submit Button -->
            <div class="submit-wrapper">
                <button type="submit" id="submitBtn" class="btn-submit">
                    <span class="btn-text">✈️ Predict Flight Delay Risk</span>
                    <span class="btn-glow"></span>
                </button>
            </div>

        </form>
    </main>

    <!-- Loading Overlay -->
    <div id="loadingOverlay" class="loading-overlay" aria-hidden="true">
        <div class="spinner-card">
            <div class="spinner"></div>
            <h3>Evaluating Random Forest Model</h3>
            <p>Processing 100 Decision Trees across input parameters...</p>
        </div>
    </div>

    <!-- Footer -->
    <footer class="footer">
        <div class="footer-container">
            <p>© 2026 Flight Delay Prediction using Machine Learning | Machine Learning Internship Portfolio</p>
        </div>
    </footer>

    <!-- JS Scripts -->
    <script src="https://cdn.jsdelivr.net/npm/flatpickr"></script>
    <script src="https://cdn.jsdelivr.net/npm/choices.js/public/assets/scripts/choices.min.js"></script>
    <script src="{{{{ url_for('static', filename='js/script.js') }}}}"></script>
</body>
</html>
"""

with open(r"c:\Users\anmol\OneDrive\Desktop\internship\project_internship2\templates\index.html", "w", encoding="utf-8") as f:
    f.write(index_html_content)

print("Updated templates/index.html successfully!")
