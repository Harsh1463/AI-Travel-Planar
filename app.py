import streamlit as st
import requests

# =====================
# PAGE SETTINGS
# =====================

st.set_page_config(
    page_title="AI Travel Planner",
    page_icon="✈️",
    layout="wide"
)

# =====================
# CUSTOM CSS
# =====================

st.markdown("""
<style>

.stApp {
    background-color: #E3F2FD;
}

h1 {
    color: #0D47A1;
    text-align: center;
}

.stButton > button {
    background-color: #1976D2;
    color: white;
    border-radius: 10px;
    height: 50px;
    width: 250px;
    font-size: 18px;
}

</style>
""", unsafe_allow_html=True)

# =====================
# WEATHER FUNCTION
# =====================

def get_weather(city):

    try:

        url = f"https://wttr.in/{city}?format=j1"

        response = requests.get(url)

        data = response.json()

        current = data["current_condition"][0]

        return {
            "temp": current["temp_C"],
            "desc": current["weatherDesc"][0]["value"]
        }

    except:
        return None

# =====================
# TITLE
# =====================

st.title("✈️ AI Travel Planner for Students")

st.write("Plan affordable and personalized trips.")
col1, col2 = st.columns(2)

with col1:
    st.info("🎒 Student-Friendly Travel Planning")

with col2:
    st.info("💰 Budget Optimization")

# =====================
# INPUTS
# =====================

st.sidebar.header("Trip Details")

destination = st.sidebar.selectbox(
    "Destination",
    ["Jaipur", "Delhi", "Goa", "Varanasi"]
)

days = st.sidebar.slider(
    "Days",
    1,
    10,
    3
)

budget = st.sidebar.number_input(
    "Budget (₹)",
    min_value=1000,
    value=5000
)

interest = st.sidebar.selectbox(
    "Interest",
    [
        "History",
        "Food",
        "Nature",
        "Adventure",
        "Photography"
    ]
)
destination_images = {
    "Jaipur": "https://images.unsplash.com/photo-1599661046289-e31897846e41",
    "Delhi": "https://images.unsplash.com/photo-1587474260584-136574528ed5",
    "Goa": "https://images.unsplash.com/photo-1512343879784-a960bf40e7f2",
    "Varanasi": "https://images.unsplash.com/photo-1561361058-c24cecae35ca"
}

st.image(destination_images[destination], use_container_width=True)

# =====================
# BUTTON
# =====================

if st.button("Generate Travel Plan"):

    st.success("Travel Plan Generated Successfully!")

    # Summary

    st.subheader("📋 Trip Summary")

    st.write(f"📍 Destination: {destination}")
    st.write(f"📅 Duration: {days} Days")
    st.write(f"💰 Budget: ₹{budget}")
    st.write(f"🎯 Interest: {interest}")

    # Cost Calculation

    hotel = 800
    food = 400
    transport = 300

    total_cost = days * (hotel + food + transport)

    st.subheader("💰 Cost Estimation")

    st.write(f"🏨 Hotel Cost: ₹{hotel * days}")
    st.write(f"🍔 Food Cost: ₹{food * days}")
    st.write(f"🚌 Transport Cost: ₹{transport * days}")

    st.metric(
        "Estimated Cost",
        f"₹{total_cost}"
    )

    if total_cost <= budget:
        st.success("✅ Trip Within Budget")
    else:
        st.error("❌ Budget Exceeded")

    # Weather

    st.subheader("🌦 Weather")

    weather = get_weather(destination)

    if weather:
        st.write(f"🌡 Temperature: {weather['temp']} °C")
        st.write(f"☁ Condition: {weather['desc']}")

    # Maps

    st.subheader("🗺 Google Maps")

    map_link = f"https://www.google.com/maps/search/{destination}"

    st.markdown(
        f"[Open {destination} in Google Maps]({map_link})"
    )

    # Itinerary

    st.subheader("📅 Day-wise Itinerary")

    attractions = {
        "Jaipur": [
            "Hawa Mahal",
            "Amber Fort",
            "City Palace"
        ],
        "Delhi": [
            "India Gate",
            "Red Fort",
            "Qutub Minar"
        ],
        "Goa": [
            "Baga Beach",
            "Fort Aguada",
            "Anjuna Beach"
        ],
        "Varanasi": [
            "Kashi Vishwanath Temple",
            "Assi Ghat",
            "Sarnath"
        ]
    }

    places = attractions[destination]

    for i in range(min(days, len(places))):

        st.write(f"### Day {i+1}")
        st.write(f"📍 Visit {places[i]}")
        st.write("🍽 Enjoy local food")
        st.write("📸 Photography")
        st.write("---")

    st.balloons()

# Footer

st.markdown("---")
st.caption("Developed by Harsh Mishra")