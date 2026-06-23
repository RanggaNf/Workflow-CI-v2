import time
import requests
import random
from prometheus_client import start_http_server, Summary, Counter, Histogram

# Create Prometheus metrics
REQUEST_TIME = Summary('model_predict_processing_seconds', 'Time spent processing prediction')
REQUEST_COUNT = Counter('model_predict_requests_total', 'Total prediction requests')
PREDICTION_SCORE = Histogram('model_prediction_score', 'Prediction scores / probabilities', buckets=[0.1, 0.3, 0.5, 0.7, 0.9])

# Waitress serving URL
SERVING_URL = "http://127.0.0.1:5001/invocations"

@REQUEST_TIME.time()
def make_prediction():
    REQUEST_COUNT.inc()
    
    # Generate random test data matching the Telco Churn features
    # This simulates real incoming requests
    data = {
        "dataframe_split": {
            "columns": [
                "gender", "SeniorCitizen", "Partner", "Dependents", "tenure", "PhoneService", "MultipleLines", 
                "InternetService", "OnlineSecurity", "OnlineBackup", "DeviceProtection", "TechSupport", 
                "StreamingTV", "StreamingMovies", "Contract", "PaperlessBilling", "PaymentMethod", 
                "MonthlyCharges", "TotalCharges"
            ],
            "data": [
                [
                    random.randint(0, 1), random.randint(0, 1), random.randint(0, 1), random.randint(0, 1), 
                    random.randint(0, 72), random.randint(0, 1), random.randint(0, 2), random.randint(0, 2), 
                    random.randint(0, 2), random.randint(0, 2), random.randint(0, 2), random.randint(0, 2), 
                    random.randint(0, 2), random.randint(0, 2), random.randint(0, 2), random.randint(0, 1), 
                    random.randint(0, 3), random.uniform(18.0, 118.0), random.uniform(18.0, 8000.0)
                ]
            ]
        }
    }
    
    try:
        response = requests.post(SERVING_URL, json=data)
        if response.status_code == 200:
            result = response.json()
            predictions = result.get("predictions", [0])
            score = float(predictions[0])
            PREDICTION_SCORE.observe(score)
            print(f"Prediction successful: {score}")
        else:
            print(f"Failed prediction. Status Code: {response.status_code}")
    except Exception as e:
        print(f"Error making request: {e}")

if __name__ == '__main__':
    # Start up the server to expose the metrics
    print("Menjalankan Prometheus Exporter...")
    print("Prometheus metrics exporter running on port 8000...")
    start_http_server(8000)
    
    # Generate requests periodically
    while True:
        make_prediction()
        time.sleep(random.uniform(0.5, 2.0))
