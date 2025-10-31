# Mobile Price Prediction Project

A complete machine learning web application for predicting mobile phone prices using FastAPI backend and interactive frontend.

## Features

- **Machine Learning Model**: Trained Gradient Boosting Regressor with 94.1% accuracy (R² score)
- **FastAPI Backend**: RESTful API with automatic documentation
- **Interactive Frontend**: Modern responsive web interface
- **Real-time Predictions**: Instant price predictions based on specifications
- **Multiple Brand Support**: Support for 70+ mobile brands
- **Model Performance Metrics**: Built-in model evaluation and confidence scores

## Project Structure

```
mobile-price-prediction/
├── main.py                 # FastAPI backend application
├── requirements.txt        # Python dependencies
├── model files/           # Trained ML models and preprocessors
│   ├── mobile_price_model.pkl
│   ├── scaler.pkl
│   ├── brand_encoder.pkl
│   └── model_config.pkl
├── static/                # Frontend files
│   ├── index.html         # Main web interface
│   ├── style.css          # Styling
│   └── script.js          # Frontend logic
└── README.md              # This file
```

## Installation

1. **Clone or download the project files**

2. **Install Python dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Ensure all model files are in the project directory**:
   - mobile_price_model.pkl
   - scaler.pkl
   - brand_encoder.pkl
   - model_config.pkl

## Running the Application

1. **Start the FastAPI server**:
   ```bash
   python main.py
   ```
   Or using uvicorn directly:
   ```bash
   uvicorn main:app --host 0.0.0.0 --port 8000 --reload
   ```

2. **Access the application**:
   - Open your web browser
   - Navigate to: `http://localhost:8000`

3. **API Documentation**:
   - Swagger UI: `http://localhost:8000/docs`
   - ReDoc: `http://localhost:8000/redoc`

## Usage

### Web Interface

1. Open the application in your browser
2. Select a mobile brand from the dropdown
3. Enter the specifications:
   - Ratings (1-5)
   - RAM (GB)
   - Storage/ROM (GB)
   - Screen Size (inches)
   - Primary Camera (MP)
   - Selfie Camera (MP)
   - Battery Power (mAh)
4. Click "Predict Price"
5. View the predicted price and model confidence

### API Endpoints

#### Get Available Brands
```http
GET /brands
```

#### Predict Single Mobile Price
```http
POST /predict
Content-Type: application/json

{
  "ratings": 4.5,
  "ram": 8,
  "rom": 128,
  "mobile_size": 6.4,
  "primary_cam": 48,
  "selfi_cam": 12,
  "battery_power": 4000,
  "brand": "Samsung"
}
```

#### Get Model Information
```http
GET /model-info
```

## Model Performance

- **Algorithm**: Gradient Boosting Regressor
- **R² Score**: 0.9410 (94.1% accuracy)
- **RMSE**: ~11,717 INR
- **MAE**: ~4,130 INR
- **Training Data**: 836 mobile phone records

## Key Features Used for Prediction

1. **Brand**: Mobile manufacturer
2. **Ratings**: User ratings (1-5 scale)
3. **RAM**: Memory in GB
4. **ROM**: Storage capacity in GB
5. **Mobile Size**: Screen size in inches
6. **Primary Camera**: Main camera megapixels
7. **Selfie Camera**: Front camera megapixels
8. **Battery Power**: Battery capacity in mAh
9. **Engineered Features**:
   - RAM to ROM ratio
   - Total camera megapixels

## Technology Stack

### Backend
- **FastAPI**: Modern Python web framework
- **Scikit-learn**: Machine learning library
- **Pandas/NumPy**: Data processing
- **Joblib**: Model serialization
- **Uvicorn**: ASGI server

### Frontend
- **HTML5**: Structure
- **CSS3**: Modern styling with gradients and animations
- **JavaScript**: Interactive functionality
- **Font Awesome**: Icons

### Machine Learning
- **Gradient Boosting Regressor**: Primary prediction model
- **Standard Scaler**: Feature normalization
- **Label Encoder**: Categorical variable encoding

## Example Predictions

### Samsung Flagship
- Brand: Samsung
- RAM: 8GB, Storage: 128GB
- Screen: 6.4", Camera: 64MP/12MP
- Battery: 4000mAh
- **Predicted Price**: ₹45,000 - ₹55,000

### Apple iPhone
- Brand: Apple
- RAM: 8GB, Storage: 128GB
- Screen: 6.1", Camera: 35MP/12MP
- Battery: 3500mAh
- **Predicted Price**: ₹80,000 - ₹1,20,000

### Budget Phone
- Brand: Redmi
- RAM: 4GB, Storage: 64GB
- Screen: 6.2", Camera: 48MP/8MP
- Battery: 4000mAh
- **Predicted Price**: ₹8,000 - ₹15,000

## Troubleshooting

### Common Issues

1. **Module not found errors**: Install dependencies with `pip install -r requirements.txt`
2. **Model files missing**: Ensure all .pkl files are in the project directory
3. **Port already in use**: Change port in main.py or kill existing process
4. **CORS errors**: The app includes CORS middleware for cross-origin requests

### Performance Tips

- Use the latest version of Python (3.8+)
- Ensure sufficient RAM for model loading
- Close unused applications for better performance

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is open source and available under the MIT License.

## Contact

For questions, issues, or contributions, please open an issue in the repository.

---

**Note**: This is a demonstration project for educational purposes. Actual mobile prices may vary significantly based on market conditions, regional differences, and other factors not captured in the model.
