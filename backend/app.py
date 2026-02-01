from flask import Flask, request, jsonify
from flask_cors import CORS 
import joblib
import pandas as pd
import os



# @app.route("/")


app = Flask(__name__)
CORS(app)

model = joblib.load("model/traffic_model.pkl")

x_columns = pd.read_csv("data/processed/X_features.csv").columns.tolist()

@app.route("/")
def home():
    return "Traffic Congestion Prediction API is running"

@app.route("/", methods=["GET"])
def root():
    return "Traffic Congestion Prediction API is LIVE"

@app.route("/predict",methods=["post"])
def predict():
    data = request.json

    input_data = {
        "temp": data["temp"],
        "rain_1h": data["rain_1h"],
        "snow_1h": data["snow_1h"],
        "clouds_all": data["clouds_all"],
        "hour": data["hour"],
        "day_of_week": data["day_of_week"],
        "is_weekend": data["is_weekend"]
    }

    for col in x_columns:
        if col.startswith('weather_main_'):
            input_data[col] = 1 if col == f"weather_main_{data['weather_main']}" else 0

    input_df = pd.DataFrame([input_data])
    input_df = input_df.reindex(columns=x_columns,fill_value=0)

    prediction = model.predict(input_df)[0]


    return jsonify({
        "congestion_level": prediction
    })         


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)





    











