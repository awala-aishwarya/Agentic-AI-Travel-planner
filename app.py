import sys
import os

sys.path.append(
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..")
    )
)

import streamlit as st

from tools.flight_tool import search_cheapest_flight
from tools.hotel_tool import recommend_hotel
from tools.places_tool import get_top_places
from tools.weather_tool import get_weather
from tools.budget_tool import estimate_budget


# Page Configuration
st.set_page_config(
    page_title="Agentic AI Travel Planner",
    page_icon="✈️",
    layout="wide"
)

# Header
st.markdown("""
# ✈️ Agentic AI Travel Planner

### Plan your trip intelligently with:
- ✈️ Flight Recommendations
- 🏨 Hotel Suggestions
- 📍 Tourist Attractions
- 🌦️ Weather Forecast
- 💰 Budget Estimation
""")

st.divider()

# Input Section
col1, col2 = st.columns(2)

with col1:
    source = st.text_input(
        "Source City",
        "Hyderabad"
    )

with col2:
    destination = st.text_input(
        "Destination City",
        "Goa"
    )

days = st.slider(
    "Number of Days",
    min_value=1,
    max_value=10,
    value=3
)

st.divider()

# Generate Plan Button
if st.button("🚀 Generate Travel Plan"):

    flight = search_cheapest_flight(
        source,
        destination
    )

    if flight is None:

        st.error(
            "No flights found for this route."
        )

    else:

        hotel = recommend_hotel(
            destination
        )

        places = get_top_places(
            destination
        )

        weather = get_weather()

        budget = estimate_budget(
            flight_cost=flight["price"],
            hotel_cost_per_night=hotel["price_per_night"],
            nights=days
        )

        st.success("Travel Plan Generated Successfully!")

        st.header("📋 Trip Summary")

        # Flight Section
        st.subheader("✈️ Flight Details")

        st.info(
            f"Airline: {flight['airline']} | "
            f"Price: ₹{flight['price']}"
        )

        # Hotel Section
        st.subheader("🏨 Hotel Details")

        st.info(
            f"{hotel['name']} | "
            f"{hotel['stars']} ⭐ | "
            f"₹{hotel['price_per_night']} per night"
        )

        # Places Section
        st.subheader("📍 Top Places To Visit")

        for place in places:

            st.write(
                f"• {place['name']} "
                f"(Rating: {place['rating']})"
            )

        # Itinerary Section
        st.subheader("🗓️ Day-wise Itinerary")

        for i in range(days):

            if i < len(places):

                st.write(
                    f"Day {i+1}: Visit "
                    f"{places[i]['name']}"
                )

            else:

                st.write(
                    f"Day {i+1}: Free Exploration"
                )

        # Weather Section
        st.subheader("🌦️ Weather Forecast")

        weather_data = []

        for day, temp in zip(
            weather["time"][:days],
            weather["temperature_2m_max"][:days]
        ):

            weather_data.append({
                "Date": day,
                "Max Temp (°C)": temp
            })

        st.table(weather_data)

        # Budget Section
        st.subheader("💰 Budget Breakdown")

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "Flight Cost",
                f"₹{budget['flight_cost']}"
            )

            st.metric(
                "Hotel Cost",
                f"₹{budget['hotel_cost']}"
            )

        with col2:
            st.metric(
                "Food Cost",
                f"₹{budget['food_cost']}"
            )

            st.metric(
                "Local Travel",
                f"₹{budget['local_travel_cost']}"
            )

        st.success(
            f"🎯 Total Estimated Budget: ₹{budget['total_budget']}"
        )