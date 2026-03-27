import requests

city = input("Enter city name: ")

url = f"https://wttr.in/{city}?format=j1"

try:
    response = requests.get(url, timeout=5)

    if response.status_code == 200:
        data = response.json()

        current = data["current_condition"][0]

        temperature = current["temp_C"]
        humidity = current["humidity"]
        weather_desc = current["weatherDesc"][0]["value"]

        print("\n🌦️ Weather Report")
        print("City:", city)
        print("Temperature:", temperature, "°C")
        print("Humidity:", humidity, "%")
        print("Condition:", weather_desc)

    else:
        print("Failed to fetch weather data")

except requests.exceptions.RequestException as e:
    print("Error:", e)
