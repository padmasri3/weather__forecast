import requests
import matplotlib.pyplot as plt

API_KEY = "65dc1cd719ca7df478fac554fed5e9a4"
BASE_URL = "http://api.openweathermap.org/data/2.5/forecast"

city = input("Enter city name: ")
params = {
    "q": city,
    "appid": API_KEY,
    "units": "metric"
}

response = requests.get(BASE_URL, params=params)
data = response.json()

if response.status_code == 200:
    dates = [entry['dt_txt'] for entry in data['list']]
    temps = [entry['main']['temp'] for entry in data['list']]

    print(f"\n5-Day Weather Forecast for {city}:")

    for i in range(0, len(dates), 8):  
        print(f"{dates[i]} - {temps[i]}°C")

    # Plot
    plt.figure(figsize=(10,5))
    plt.plot(dates, temps, marker="o")
    plt.xticks(rotation=45)
    plt.xlabel("Date-Time")
    plt.ylabel("Temperature (°C)")
    plt.title(f"Temperature Trend for {city}")
    plt.tight_layout()
    plt.show()

else:
    print("Error:", data.get("message", "Failed to fetch data"))
