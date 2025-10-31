
#!/usr/bin/env python3
"""
Mobile Price Prediction Application Launcher
"""
import subprocess
import sys
import os
import webbrowser
import time

def check_dependencies():
    """Check if required packages are installed"""
    required_packages = [
        'fastapi', 'uvicorn', 'scikit-learn', 
        'pandas', 'numpy', 'joblib'
    ]

    missing_packages = []
    for package in required_packages:
        try:
            __import__(package)
        except ImportError:
            missing_packages.append(package)

    if missing_packages:
        print(f"Missing packages: {missing_packages}")
        print("Installing requirements...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])

def start_server():
    """Start the FastAPI server"""
    print("Starting Mobile Price Prediction Server...")
    print("Server will be available at: http://localhost:8000")
    print("Press Ctrl+C to stop the server")

    # Start the server
    try:
        # Open browser after a short delay
        def open_browser():
            time.sleep(2)
            webbrowser.open("http://localhost:8000")

        import threading
        browser_thread = threading.Thread(target=open_browser)
        browser_thread.daemon = True
        browser_thread.start()

        # Start the server
        subprocess.run([sys.executable, "main.py"])

    except KeyboardInterrupt:
        print("\nServer stopped.")
    except Exception as e:
        print(f"Error starting server: {e}")

if __name__ == "__main__":
    print("Mobile Price Prediction Application")
    print("=" * 40)

    # Check if model files exist
    model_files = [
        'mobile_price_model.pkl',
        'scaler.pkl', 
        'brand_encoder.pkl',
        'model_config.pkl'
    ]

    missing_files = [f for f in model_files if not os.path.exists(f)]
    if missing_files:
        print(f"Error: Missing model files: {missing_files}")
        print("Please ensure all model files are in the project directory.")
        sys.exit(1)

    check_dependencies()
    start_server()
