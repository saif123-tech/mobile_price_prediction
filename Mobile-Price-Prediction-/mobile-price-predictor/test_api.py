
import requests
import json

# Base URL for the API
BASE_URL = "http://localhost:8000"

def test_api():
    """Test the mobile price prediction API"""

    print("Testing Mobile Price Prediction API")
    print("=" * 40)

    # Test 1: Get available brands
    print("1. Testing /brands endpoint...")
    try:
        response = requests.get(f"{BASE_URL}/brands")
        if response.status_code == 200:
            brands = response.json()["brands"]
            print(f"✓ Found {len(brands)} brands")
            print(f"Sample brands: {brands[:5]}")
        else:
            print(f"✗ Error: {response.status_code}")
    except Exception as e:
        print(f"✗ Error: {e}")

    print()

    # Test 2: Get model info
    print("2. Testing /model-info endpoint...")
    try:
        response = requests.get(f"{BASE_URL}/model-info")
        if response.status_code == 200:
            info = response.json()
            print(f"✓ Model: {info['model_name']}")
            print(f"✓ R² Score: {info['performance']['r2']:.4f}")
        else:
            print(f"✗ Error: {response.status_code}")
    except Exception as e:
        print(f"✗ Error: {e}")

    print()

    # Test 3: Make prediction
    print("3. Testing /predict endpoint...")
    test_data = {
        "ratings": 4.5,
        "ram": 8,
        "rom": 128,
        "mobile_size": 6.4,
        "primary_cam": 48,
        "selfi_cam": 12,
        "battery_power": 4000,
        "brand": "Samsung"
    }

    try:
        response = requests.post(
            f"{BASE_URL}/predict",
            headers={"Content-Type": "application/json"},
            data=json.dumps(test_data)
        )

        if response.status_code == 200:
            result = response.json()
            print(f"✓ Predicted Price: ₹{result['predicted_price']:,.2f}")
            print(f"✓ Model Used: {result['model_used']}")
            print(f"✓ Confidence: {result['confidence_score']*100:.1f}%")
        else:
            print(f"✗ Error: {response.status_code}")
            print(f"Response: {response.text}")
    except Exception as e:
        print(f"✗ Error: {e}")

    print()
    print("Testing completed!")

if __name__ == "__main__":
    test_api()
