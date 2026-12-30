
import requests


def get_coordinates(city):
    url = "https://geocoding-api.open-meteo.com/v1/search"

    params = {
        "name": city,
        "count": 1,
        "language": "en",
        "format": "json"
    }

    response = requests.get(url, params=params, timeout=15)
    response.raise_for_status()

    data = response.json()

    if not data.get("results"):
        return None

    place = data["results"][0]

    return {
        "latitude": place["latitude"],
        "longitude": place["longitude"],
        "name": place["name"],
        "country": place.get("country", "Unknown")
    }


def get_weather(latitude, longitude):
    url = "https://api.open-meteo.com/v1/forecast"

    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": (
            "temperature_2m,"
            "relative_humidity_2m,"
            "apparent_temperature,"
            "weather_code,"
            "wind_speed_10m"
        ),
        "timezone": "auto"
    }

    response = requests.get(url, params=params, timeout=15)
    response.raise_for_status()

    return response.json()["current"]


def weather_description(code):
    descriptions = {
        0: "Clear sky",
        1: "Mainly clear",
        2: "Partly cloudy",
        3: "Overcast",
        45: "Fog",
        48: "Depositing rime fog",
        51: "Light drizzle",
        53: "Moderate drizzle",
        55: "Dense drizzle",
        61: "Slight rain",
        63: "Moderate rain",
        65: "Heavy rain",
        71: "Slight snow",
        73: "Moderate snow",
        75: "Heavy snow",
        80: "Rain showers",
        81: "Moderate rain showers",
        82: "Violent rain showers",
        95: "Thunderstorm"
    }

    return descriptions.get(code, "Other weather conditions")


def main():
    print("=" * 45)
    print("          WEATHER INFORMATION APP")
    print("=" * 45)

    while True:
        city = input(
            "\nEnter city name (or type exit): "
        ).strip()

        if city.lower() == "exit":
            print("Thank you for using Weather App!")
            break

        if not city:
            print("Please enter a city name.")
            continue

        try:
            location = get_coordinates(city)

            if location is None:
                print("City not found. Please try again.")
                continue

            weather = get_weather(
                location["latitude"],
                location["longitude"]
            )

            print("\n========== WEATHER REPORT ==========")
            print(
                f"City: {location['name']}, "
                f"{location['country']}"
            )
            print(
                f"Temperature: {weather['temperature_2m']} °C"
            )
            print(
                f"Feels Like: {weather['apparent_temperature']} °C"
            )
            print(
                f"Humidity: {weather['relative_humidity_2m']}%"
            )
            print(
                f"Wind Speed: {weather['wind_speed_10m']} km/h"
            )
            print(
                "Weather: "
                + weather_description(weather["weather_code"])
            )
            print("====================================")

        except requests.exceptions.RequestException as error:
            print("Network/API error:", error)

        except (KeyError, TypeError, ValueError):
            print("Unable to process the weather information.")


if __name__ == "__main__":
    main()
