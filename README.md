# ✈️ Agentic AI Travel Planner

## Overview

Agentic AI Travel Planner is an intelligent travel planning application developed using Python and Streamlit. The system helps users plan trips by recommending flights, hotels, tourist attractions, weather forecasts, and budget estimates in a single platform.

The project follows a modular Agentic AI architecture where independent tools work together through a Travel Agent to generate a complete travel itinerary.

---

## Features

### ✈️ Flight Recommendation

* Finds the cheapest available flight between source and destination cities.
* Reads flight information from a structured JSON dataset.

### 🏨 Hotel Recommendation

* Suggests the best-rated hotel in the selected destination.
* Displays hotel rating, price, and amenities.

### 📍 Tourist Attraction Discovery

* Recommends top tourist places based on ratings.
* Helps users plan sightseeing activities.

### 🌦️ Weather Forecast

* Fetches weather data using the Open-Meteo API.
* Displays daily temperature forecasts.

### 💰 Budget Estimation

* Calculates total travel expenses including:

  * Flight Cost
  * Hotel Cost
  * Food Expenses
  * Local Transportation Cost

### 🗓️ Day-wise Itinerary Generation

* Automatically generates a daily travel schedule.

### 🌐 Streamlit Web Interface

* User-friendly web application.
* Interactive travel planning experience.

---

# Project Architecture

User
↓
Streamlit Web Interface
↓
Travel Agent
↓
-

| Flight Tool | Hotel Tool | Places Tool |
| Weather Tool | Budget Tool |
------------------------------

↓
Travel Plan

---

# Project Structure

```text
Agentic-AI-Travel-Planner
│
├── agent
│   ├── __init__.py
│   └── travel_agent.py
│
├── app
│   └── app.py
│
├── data
│   ├── flights.json
│   ├── hotels.json
│   └── places.json
│
├── tools
│   ├── __init__.py
│   ├── flight_tool.py
│   ├── hotel_tool.py
│   ├── places_tool.py
│   ├── weather_tool.py
│   └── budget_tool.py
│
├── tests
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

# Technologies Used

* Python
* Streamlit
* JSON
* Open-Meteo API
* LangChain
* Pandas
* Requests

---

# How It Works

### Step 1: User Input

The user enters:

* Source City
* Destination City
* Number of Days

### Step 2: Travel Agent

The Travel Agent coordinates all tools.

### Step 3: Tool Execution

The following tools are executed:

#### Flight Tool

Finds the cheapest flight.

#### Hotel Tool

Finds the best hotel.

#### Places Tool

Finds top tourist attractions.

#### Weather Tool

Fetches weather forecasts.

#### Budget Tool

Calculates travel expenses.

### Step 4: Final Travel Plan

The application displays:

* Flight Details
* Hotel Details
* Tourist Attractions
* Weather Forecast
* Day-wise Itinerary
* Budget Breakdown

---

# Installation

## Clone Repository

```bash
git clone https://github.com/yourusername/Agentic-AI-Travel-Planner.git
cd Agentic-AI-Travel-Planner
```

## Create Virtual Environment

```bash
python -m venv venv
```

Activate:

### Windows

```bash
venv\Scripts\activate
```

### Linux/Mac

```bash
source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Run Application

```bash
streamlit run app/app.py
```

Open browser:

```text
http://localhost:8501
```

---

# Sample Input

```text
Source City: Hyderabad
Destination City: Goa
Days: 4
```

---

# Sample Output

Flight:

* Air India

Hotel:

* Royal Heritage

Places:

* Famous Park
* Beautiful Park
* Popular Lake

Weather Forecast:

* Day 1: 34.8°C
* Day 2: 34.3°C
* Day 3: 35.1°C
* Day 4: 34.9°C

Budget:

* Flight Cost: ₹7299
* Hotel Cost: ₹4928
* Food Cost: ₹4000
* Local Travel Cost: ₹2000

Total Budget:
₹18,227

---

# Advantages

* Easy travel planning
* Budget estimation
* Weather-aware recommendations
* Modular architecture
* Scalable design
* User-friendly interface

---

# Future Enhancements

* OpenAI Integration
* Gemini Integration
* Real-time Flight APIs
* Real-time Hotel APIs
* Personalized Recommendations
* Voice-Based Travel Assistant
* Mobile Application Version

---

# Conclusion

Agentic AI Travel Planner successfully combines flight recommendations, hotel suggestions, tourist attraction discovery, weather forecasting, and budget estimation into a single intelligent platform. The modular tool-based architecture makes the system scalable and suitable for future AI integration using OpenAI, Gemini, or other Large Language Models.

---

## Author

**Awala Aishwarya**
B.Tech - Artificial Intelligence and Machine Learning (AIML)

## License

This project is developed for educational and academic purposes.
