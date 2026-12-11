import requests

API_KEY = "your_api_key"  #Replace with your OpenWeatherMap API Key
BASE_URL = "http://api.openweathermap.org/data/2.5/weather?"

city = input("Enter city name: ")
url = f"{BASE_URL}q={city}&appid={API_KEY}&units=metric"

response = requests.get(url)
data = response.json()

if data["cod"] != "404":
    weather = data["main"]
    temperature = weather["temp"]
    description = data["weather"][0]["description"]
    print(f"Temperature: {temperature}°c")
    print(f"Weather: {description.capitalize()}")
else:
    print("City not found.")
