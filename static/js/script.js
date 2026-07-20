// Modern UI Component Initialization & Client-Side Validation

document.addEventListener('DOMContentLoaded', () => {
    
    // -------------------------------------------------------------------------
    // 1. Initialize Flatpickr Date Picker with Enhanced Year/Month Navigation
    // -------------------------------------------------------------------------
    const dateInput = document.getElementById('order_date_str');
    if (dateInput && typeof flatpickr !== 'undefined') {
        flatpickr(dateInput, {
            dateFormat: "Y-m-d",            // Standard YYYY-MM-DD format for Flask backend
            altInput: true,                 // Use user-friendly display input
            altFormat: "F j, Y",            // Display format e.g. "November 25, 2024"
            altInputClass: "form-control date-picker-input", // Custom class for styling
            defaultDate: dateInput.value || "2024-11-25",
            minDate: "2010-01-01",          // Allow year selection back to 2010
            maxDate: "2035-12-31",          // Allow year selection up to 2035
            monthSelectorType: "dropdown", // Render month selector as dropdown
            animate: true,
            clickOpens: true,
            disableMobile: true,            // Disable native mobile picker to enforce unified Flatpickr UI
            ariaDateFormat: "Y-m-d",
            onReady: function(selectedDates, dateStr, instance) {
                // Style altInput explicitly
                if (instance.altInput) {
                    instance.altInput.setAttribute('aria-label', 'Order Date Picker');
                    instance.altInput.placeholder = 'Select Order Date...';
                }
            },
            onChange: function(selectedDates, dateStr, instance) {
                // Ensure underlying input holds YYYY-MM-DD
                if (instance.altInput) {
                    instance.altInput.style.borderColor = 'var(--input-border)';
                }
                dateInput.style.borderColor = 'var(--input-border)';
            }
        });
    }

    // -------------------------------------------------------------------------
    // 2. Initialize Choices.js Searchable Dropdown for Country Selection
    // -------------------------------------------------------------------------
    const countrySelect = document.getElementById('country');
    if (countrySelect && typeof Choices !== 'undefined') {
        new Choices(countrySelect, {
            searchEnabled: true,
            searchPlaceholderValue: 'Type to search country...',
            itemSelectText: 'Click to select',
            shouldSort: false,
            placeholder: true,
            placeholderValue: 'Select Destination Country'
        });
    }

    // -------------------------------------------------------------------------
    // 3. Client-Side Form Validation & Interactivity
    // -------------------------------------------------------------------------
    const form = document.getElementById('predictionForm');
    const loadingOverlay = document.getElementById('loadingOverlay');

    if (form) {
        form.addEventListener('submit', (e) => {
            let isValid = true;
            let firstInvalidInput = null;

            // Check required fields
            const requiredFields = form.querySelectorAll('[required]');
            requiredFields.forEach(field => {
                if (!field.value || field.value.trim() === '') {
                    isValid = false;
                    field.style.borderColor = 'var(--warning-red)';
                    if (!firstInvalidInput) firstInvalidInput = field;
                } else {
                    field.style.borderColor = 'var(--input-border)';
                }
            });

            // Validate non-negative numbers
            const numericChecks = [
                { id: 'sales', min: 0 },
                { id: 'quantity', min: 1 },
                { id: 'discount', min: 0, max: 0.8 },
                { id: 'shipping_cost', min: 0 }
            ];

            numericChecks.forEach(item => {
                const el = document.getElementById(item.id);
                if (el) {
                    const val = parseFloat(el.value);
                    if (isNaN(val) || val < item.min || (item.max !== undefined && val > item.max)) {
                        isValid = false;
                        el.style.borderColor = 'var(--warning-red)';
                        if (!firstInvalidInput) firstInvalidInput = el;
                    }
                }
            });

            if (!isValid) {
                e.preventDefault();
                alert('⚠️ Please ensure all required fields are correctly filled before submitting.');
                if (firstInvalidInput) {
                    firstInvalidInput.focus();
                }
                return false;
            }

            // Display loading overlay during form submission
            if (loadingOverlay) {
                loadingOverlay.style.display = 'flex';
                loadingOverlay.setAttribute('aria-hidden', 'false');
            }
        });
    }
});
