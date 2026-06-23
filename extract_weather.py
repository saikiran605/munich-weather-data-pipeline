≈import requests
import pandas as pd
from datetime import datetime

API_KEY = "acd7ff395039f54be2aa14e3ce7436f9"

city = "Munich"

url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

response = requests.get(url)
data = response.json()

weather_data = {
    "city": data["name"],
    "temperature": data["main"]["temp"],
    "humidity": data["main"]["humidity"],
    "pressure": data["main"]["pressure"],
    "wind_speed": data["wind"]["speed"],
    "weather": data["weather"][0]["main"],
    "timestamp": datetime.now()
}

df = pd.DataFrame([weather_data])

df.to_csv("weather_api.csv", index=False)

print(df)
