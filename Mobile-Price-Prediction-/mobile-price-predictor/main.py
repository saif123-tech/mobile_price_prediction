
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
import joblib
import pickle
import numpy as np
from typing import List
import uvicorn
import warnings
import sklearn

# Suppress scikit-learn version warnings
warnings.filterwarnings("ignore", category=sklearn.exceptions.InconsistentVersionWarning)

# Load the trained model and preprocessing objects
model = joblib.load('mobile_price_model.pkl')
scaler = joblib.load('scaler.pkl')
brand_encoder = joblib.load('brand_encoder.pkl')

with open('model_config.pkl', 'rb') as f:
    config = pickle.load(f)

app = FastAPI(title="Mobile Price Prediction API", version="1.0.0")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")

class MobilePredictionRequest(BaseModel):
    ratings: float
    ram: float
    rom: float
    mobile_size: float
    primary_cam: int
    selfi_cam: float
    battery_power: int
    brand: str

class PredictionResponse(BaseModel):
    predicted_price: float
    model_used: str
    confidence_score: float

@app.get("/")
async def serve_frontend():
    """Serve the main HTML page"""
    return FileResponse('static/index.html')

@app.get("/brands")
async def get_available_brands():
    """Get list of available brands"""
    return {"brands": list(config['brand_mapping'].keys())}

@app.get("/model-info")
async def get_model_info():
    """Get information about the trained model"""
    return {
        "model_name": config['model_name'],
        "performance": config['model_performance'],
        "features": config['feature_names']
    }

@app.post("/predict", response_model=PredictionResponse)
async def predict_mobile_price(request: MobilePredictionRequest):
    """Predict mobile price based on features"""
    try:
        # Get brand encoding
        brand_encoded = config['brand_mapping'].get(request.brand, 0)

        # Create engineered features
        ram_rom_ratio = request.ram / (request.rom + 1)
        camera_total = request.primary_cam + request.selfi_cam

        # Prepare input data
        input_data = np.array([[
            request.ratings, request.ram, request.rom, request.mobile_size,
            request.primary_cam, request.selfi_cam, request.battery_power,
            brand_encoded, ram_rom_ratio, camera_total
        ]])

        # Make prediction
        prediction = model.predict(input_data)[0]

        # Ensure non-negative price
        predicted_price = max(0, prediction)

        # Calculate confidence score (simplified)
        confidence = min(0.95, config['model_performance']['r2'])

        return PredictionResponse(
            predicted_price=round(predicted_price, 2),
            model_used=config['model_name'],
            confidence_score=round(confidence, 4)
        )

    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Prediction error: {str(e)}")

@app.get("/predict-batch")
async def predict_batch_prices(
    ratings: List[float],
    ram: List[float],
    rom: List[float],
    mobile_size: List[float],
    primary_cam: List[int],
    selfi_cam: List[float],
    battery_power: List[int],
    brands: List[str]
):
    """Predict prices for multiple mobiles"""
    try:
        predictions = []

        for i in range(len(ratings)):
            brand_encoded = config['brand_mapping'].get(brands[i], 0)
            ram_rom_ratio = ram[i] / (rom[i] + 1)
            camera_total = primary_cam[i] + selfi_cam[i]

            input_data = np.array([[
                ratings[i], ram[i], rom[i], mobile_size[i],
                primary_cam[i], selfi_cam[i], battery_power[i],
                brand_encoded, ram_rom_ratio, camera_total
            ]])

            prediction = model.predict(input_data)[0]
            predictions.append(max(0, prediction))

        return {"predictions": predictions}

    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Batch prediction error: {str(e)}")

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
