
// Global variables
let availableBrands = [];

// Initialize the application
document.addEventListener('DOMContentLoaded', function() {
    loadBrands();
    loadModelInfo();
    setupFormSubmission();
});

// Load available brands from API
async function loadBrands() {
    try {
        const response = await fetch('/brands');
        const data = await response.json();
        availableBrands = data.brands;

        const brandSelect = document.getElementById('brand');
        brandSelect.innerHTML = '<option value="">Select Brand</option>';

        availableBrands.forEach(brand => {
            const option = document.createElement('option');
            option.value = brand;
            option.textContent = brand;
            brandSelect.appendChild(option);
        });
    } catch (error) {
        console.error('Error loading brands:', error);
        showError('Failed to load brands. Please refresh the page.');
    }
}

// Load model information
async function loadModelInfo() {
    try {
        const response = await fetch('/model-info');
        const data = await response.json();

        document.getElementById('modelName').textContent = data.model_name;
        document.getElementById('r2Score').textContent = data.performance.r2.toFixed(4);
        document.getElementById('rmse').textContent = data.performance.rmse.toFixed(2);
    } catch (error) {
        console.error('Error loading model info:', error);
    }
}

// Setup form submission
function setupFormSubmission() {
    const form = document.getElementById('predictionForm');
    form.addEventListener('submit', async function(e) {
        e.preventDefault();
        await makePrediction();
    });
}

// Make prediction
async function makePrediction() {
    const formData = new FormData(document.getElementById('predictionForm'));
    const data = {
        ratings: parseFloat(formData.get('ratings')),
        ram: parseFloat(formData.get('ram')),
        rom: parseFloat(formData.get('rom')),
        mobile_size: parseFloat(formData.get('mobile_size')),
        primary_cam: parseInt(formData.get('primary_cam')),
        selfi_cam: parseFloat(formData.get('selfi_cam')),
        battery_power: parseInt(formData.get('battery_power')),
        brand: formData.get('brand')
    };

    // Validate data
    if (!data.brand) {
        showError('Please select a brand.');
        return;
    }

    showLoading(true);

    try {
        const response = await fetch('/predict', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(data)
        });

        if (!response.ok) {
            const errorData = await response.json();
            throw new Error(errorData.detail || 'Prediction failed');
        }

        const result = await response.json();
        displayResult(result);

    } catch (error) {
        console.error('Error making prediction:', error);
        showError('Prediction failed: ' + error.message);
    } finally {
        showLoading(false);
    }
}

// Display prediction result
function displayResult(result) {
    document.getElementById('predictedPrice').textContent = formatPrice(result.predicted_price);
    document.getElementById('modelUsed').textContent = result.model_used;
    document.getElementById('confidence').textContent = (result.confidence_score * 100).toFixed(1);

    const resultSection = document.getElementById('resultSection');
    resultSection.style.display = 'block';
    resultSection.scrollIntoView({ behavior: 'smooth' });

    // Add success animation
    resultSection.classList.add('success');
    setTimeout(() => {
        resultSection.classList.remove('success');
    }, 3000);
}

// Format price with Indian numbering system
function formatPrice(price) {
    return new Intl.NumberFormat('en-IN').format(Math.round(price));
}

// Show/hide loading
function showLoading(show) {
    const loading = document.getElementById('loading');
    loading.style.display = show ? 'flex' : 'none';
}

// Show error message
function showError(message) {
    // Remove existing error messages
    const existingErrors = document.querySelectorAll('.error');
    existingErrors.forEach(error => error.remove());

    const errorDiv = document.createElement('div');
    errorDiv.className = 'error';
    errorDiv.textContent = message;

    const form = document.getElementById('predictionForm');
    form.appendChild(errorDiv);

    setTimeout(() => {
        errorDiv.remove();
    }, 5000);
}

// Fill example data
function fillExample(type) {
    const examples = {
        samsung: {
            brand: 'Samsung',
            ratings: 4.4,
            ram: 8,
            rom: 128,
            mobile_size: 6.4,
            primary_cam: 64,
            selfi_cam: 12,
            battery_power: 4000
        },
        apple: {
            brand: 'Apple',
            ratings: 4.7,
            ram: 8,
            rom: 128,
            mobile_size: 6.1,
            primary_cam: 35,
            selfi_cam: 12,
            battery_power: 3500
        },
        budget: {
            brand: 'Redmi',
            ratings: 4.3,
            ram: 4,
            rom: 64,
            mobile_size: 6.2,
            primary_cam: 48,
            selfi_cam: 8,
            battery_power: 4000
        }
    };

    const example = examples[type];
    if (example) {
        Object.keys(example).forEach(key => {
            const element = document.getElementById(key);
            if (element) {
                element.value = example[key];
            }
        });

        // Show success message
        const successDiv = document.createElement('div');
        successDiv.className = 'success';
        successDiv.textContent = `${type.charAt(0).toUpperCase() + type.slice(1)} example loaded!`;

        const form = document.getElementById('predictionForm');
        form.appendChild(successDiv);

        setTimeout(() => {
            successDiv.remove();
        }, 3000);
    }
}

// Add input validation
document.addEventListener('DOMContentLoaded', function() {
    const numericInputs = document.querySelectorAll('input[type="number"]');

    numericInputs.forEach(input => {
        input.addEventListener('input', function() {
            const value = parseFloat(this.value);
            const min = parseFloat(this.min);
            const max = parseFloat(this.max);

            if (value < min) {
                this.setCustomValidity(`Value must be at least ${min}`);
            } else if (value > max) {
                this.setCustomValidity(`Value must be at most ${max}`);
            } else {
                this.setCustomValidity('');
            }
        });
    });
});

// Add keyboard shortcuts
document.addEventListener('keydown', function(e) {
    // Ctrl/Cmd + Enter to submit form
    if ((e.ctrlKey || e.metaKey) && e.key === 'Enter') {
        e.preventDefault();
        document.getElementById('predictionForm').dispatchEvent(new Event('submit'));
    }

    // Escape to close result section
    if (e.key === 'Escape') {
        const resultSection = document.getElementById('resultSection');
        if (resultSection.style.display === 'block') {
            resultSection.style.display = 'none';
        }
    }
});

// Add smooth scrolling for better UX
function smoothScroll(element) {
    element.scrollIntoView({
        behavior: 'smooth',
        block: 'center'
    });
}

// Performance monitoring
let startTime;
const originalFetch = window.fetch;
window.fetch = function(...args) {
    startTime = performance.now();
    return originalFetch.apply(this, args).then(response => {
        const endTime = performance.now();
        console.log(`API call took ${endTime - startTime} milliseconds`);
        return response;
    });
};
