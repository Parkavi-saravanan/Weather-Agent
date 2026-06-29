import json

from tools import get_weather
from memory import load_memory, save_memory
from prompts import SYSTEM_PROMPT


def agent_loop(user_input):

    memory = load_memory()

    city = user_input.strip()

    weather = get_weather(city)

    if weather is None:
        return f"❌ Sorry, I couldn't find weather information for '{city}'."

    response = f"""
📍 {weather['city']}, {weather['country']}

🌡 Temperature: {weather['temperature']}°C
🤗 Feels Like: {weather['feels_like']}°C
💧 Humidity: {weather['humidity']}%
🌤 Condition: {weather['weather']}
💨 Wind Speed: {weather['wind_speed']} m/s
"""

    memory.append({"role": "user", "content": user_input})
    memory.append({"role": "assistant", "content": response})

    save_memory(memory)

    return response


if __name__ == "__main__":

    print("Weather Agent is running. Type 'exit' to stop.\n")

    while True:

        user_input = input("You: ")

        if user_input.lower() == "exit":
            print("Goodbye!")
            break

        try:

            answer = agent_loop(user_input)
            print(answer)

        except Exception as e:

            print("Error:", e)