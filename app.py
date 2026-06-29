import re
import streamlit as st
from tools import get_weather


def extract_city(text):

    text = text.lower()

    patterns = [
        r"weather in (.+)",
        r"temperature in (.+)",
        r"in (.+)"
    ]

    for pattern in patterns:
        match = re.search(pattern, text)

        if match:
            return match.group(1).strip().title()

    return text.strip().title()


st.set_page_config(
    page_title="Weather Agent",
    page_icon="🌦️"
)

st.title("🌦️ Weather Agent")
st.write("Ask me about the weather in any city!")

if "messages" not in st.session_state:
    st.session_state.messages = []


for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])


user_input = st.chat_input(
    "Example: What's the weather in Chennai?"
)


if user_input:

    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    city = extract_city(user_input)

    weather_data = get_weather(city)

    if weather_data:

        response = f"""
📍 {weather_data['city']}, {weather_data['country']}

🌡️ Temperature: {weather_data['temperature']} °C

🥵 Feels Like: {weather_data['feels_like']} °C

💧 Humidity: {weather_data['humidity']}%

🌤️ Condition: {weather_data['weather']}

💨 Wind Speed: {weather_data['wind_speed']} m/s
"""

    else:

        response = f"❌ Sorry, I couldn't find weather information for '{city}'."

    st.session_state.messages.append(
        {"role": "assistant", "content": response}
    )

    st.rerun()