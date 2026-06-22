🚦 Traffic Congestion Prediction System (AI + ML)

🔗 Live Demo:
https://ornate-biscochitos-fea660.netlify.app/

📌 Project Overview

The Traffic Congestion Prediction System is an AI-powered web application that predicts traffic congestion levels for any city using machine learning and visualizes the results on an interactive map.

The system combines:

A machine learning backend API for prediction

A modern single-page frontend for visualization

Real-time city search & map interaction

This project is designed for smart city use cases, logistics planning, and traffic analytics, and is fully suitable as a freelancing or portfolio project.

🎯 Key Features

🌍 Search Any City Worldwide (OpenStreetMap)

🗺️ Interactive Map Visualization (Leaflet.js)

🤖 ML-Based Traffic Congestion Prediction

🎨 Dynamic Congestion Zones

🟢 Low

🟠 Medium

🔴 High

⚡ Fast, Single HTML File Frontend

☁️ Fully Deployed (Frontend + Backend)

💼 Freelance & Interview Ready

🧠 Machine Learning Details

The backend model predicts traffic congestion using:

🔢 Input Features

Temperature

Rain in last hour

Snow in last hour

Cloud coverage

Hour of day

Day of week

Weekend indicator

Weather condition (Clear, Rain, Clouds, etc.)

🎯 Output

Congestion Level: Low, Medium, or High

The model was trained using historical traffic and weather data and exposed via a REST API.

🏗️ Project Architecture
Frontend (Netlify)
│
│  Single HTML File (HTML + CSS + JS)
│  Leaflet Map + City Search
│
└── fetch() API calls
     ↓
Backend (Render)
│
│  Flask REST API
│  Machine Learning Model
│
└── /predict endpoint (JSON)

🌐 Tech Stack
Frontend

HTML5

CSS3

Vanilla JavaScript

Leaflet.js

OpenStreetMap (Nominatim)

Backend

Python

Flask

Scikit-learn

Pandas

Joblib

Deployment

Frontend: Netlify

Backend: Render

🔌 API Details
Endpoint
POST /predict

Request (JSON)
{
  "temp": 30,
  "rain_1h": 0,
  "snow_1h": 0,
  "clouds_all": 40,
  "hour": 18,
  "day_of_week": 2,
  "is_weekend": 0,
  "weather_main": "Clear"
}

Response (JSON)
{
  "congestion_level": "Medium"
}

🚀 How to Run Locally (Frontend Only)

Clone the repository

Open index.html in your browser

Ensure backend API is running and public

Use the Predict button

💼 Freelancing Use Case

This project can be offered as:

AI Traffic Dashboard

Smart City Analytics Tool

Logistics Route Planning System

ML API + Dashboard Integration

Customizations Possible

City-wise traffic zones

Heatmaps

Time-based predictions

User authentication

Admin dashboard

Paid traffic APIs integration

🎓 Learning Outcomes

End-to-end ML project deployment

Frontend-backend integration

REST API usage

Map-based data visualization

Real-world freelancing architecture

## Future Improvements
- Live traffic API integration
- Route optimization
- Traffic heatmap visualization
- Mobile application support
- Real-time congestion alerts

⭐ Final Note

This project demonstrates a complete production-style ML system, not just a model or a UI. It reflects real-world deployment practices used in industry and freelancing.
