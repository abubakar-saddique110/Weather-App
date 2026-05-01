import requests

api_key = "b0d0c99e0428231f190551d821039150"

city = input("Enter city name: ")

url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

response = requests.get(url)
data = response.json()

if data["cod"] == 200:
    temperature = data["main"]["temp"]
    humidity = data["main"]["humidity"]
    condition = data["weather"][0]["description"]
    
    print("=" * 40)
    print(f"Weather in {city}:")
    print(f"Temperature: {temperature}°C")
    print(f"Humidity: {humidity}%")
    print(f"Condition: {condition}")
    print("=" * 40)

else:
    print("City not found! Please try again!")
    import requests
from datetime import datetime

api_key = "b0d0c99e0428231f190551d821039150"

while True:
    print("=" * 40)
    print("       WEATHER APP       ")
    print("=" * 40)
    print("1. Check Weather")
    print("2. 5 Day Forecast")
    print("3. Exit")
    print("=" * 40)

    choice = input("Select option (1-3): ")

    if choice == "1":
        city = input("Enter city name: ")
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
        response = requests.get(url)
        data = response.json()

        if data["cod"] == 200:
            temperature = data["main"]["temp"]
            min_temp = data["main"]["temp_min"]
            max_temp = data["main"]["temp_max"]
            humidity = data["main"]["humidity"]
            condition = data["weather"][0]["description"]
            wind_speed = data["wind"]["speed"]
            sunrise = datetime.fromtimestamp(data["sys"]["sunrise"]).strftime("%I:%M %p")
            sunset = datetime.fromtimestamp(data["sys"]["sunset"]).strftime("%I:%M %p")

            print("=" * 40)
            print(f"Weather in {city}:")
            print(f"Temperature: {temperature}°C")
            print(f"Min Temp: {min_temp}°C")
            print(f"Max Temp: {max_temp}°C")
            print(f"Humidity: {humidity}%")
            print(f"Condition: {condition}")
            print(f"Wind Speed: {wind_speed} m/s")
            print(f"Sunrise: {sunrise}")
            print(f"Sunset: {sunset}")
            print("=" * 40)

        else:
            print("City not found! Please try again!")

    elif choice == "2":
        city = input("Enter city name: ")
        url = f"https://api.openweathermap.org/data/2.5/forecast?q={city}&appid={api_key}&units=metric"
        response = requests.get(url)
        data = response.json()

        if data["cod"] == "200":
            print("=" * 40)
            print(f"5 Day Forecast for {city}:")
            print("=" * 40)

            for item in data["list"][::8]:
                date = item["dt_txt"]
                temp = item["main"]["temp"]
                condition = item["weather"][0]["description"]
                print(f"Date: {date}")
                print(f"Temp: {temp}°C")
                print(f"Condition: {condition}")
                print("-" * 40)

        else:
            print("City not found! Please try again!")

    elif choice == "3":
        print("Thank you for using Weather App!")
        break

    else:
        print("Invalid option! Please select 1-3!")