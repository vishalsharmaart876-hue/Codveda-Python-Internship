import requests

def get_city_coordinates(city):
    url = "https://geocoding-api.open-meteo.com/v1/search"

    params = {
        "name": city,
        "count": 1,
        "language": "en",
        "format": "json"
    }

    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()

    data = response.json()

    if "results" not in data or not data["results"]:
        raise ValueError("City not found!")

    return data["results"][0]


def get_weather(latitude, longitude):
    url = "https://api.open-meteo.com/v1/forecast"

    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": "temperature_2m,relative_humidity_2m,wind_speed_10m"
    }

    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()

    data = response.json()

    if "current" not in data:
        raise ValueError("Invalid weather response!")

    return data["current"]


def main():
    city = input("Enter city name: ").strip()

    if not city:
        print("Please enter a city name.")
        return

    try:
        location = get_city_coordinates(city)

        weather = get_weather(
            location["latitude"],
            location["longitude"]
        )

        print("\n----- Weather Report -----")
        print("City:", location["name"])
        print("Country:", location.get("country", "Unknown"))
        print("Temperature:", weather["temperature_2m"], "°C")
        print("Humidity:", weather["relative_humidity_2m"], "%")
        print("Wind Speed:", weather["wind_speed_10m"], "km/h")

    except requests.exceptions.RequestException as e:
        print("API request failed:", e)

    except (ValueError, KeyError, TypeError) as e:
        print("Invalid API response:", e)


if __name__ == "__main__":
    main()