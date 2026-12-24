
# ==========================================================
# PROJECT: LIVE WEATHER CHECK
# TASK: 6 - PYTHON PROGRAMMING INTERNSHIP
# ==========================================================


# ==========================================================
# SECTION 1: IMPORT REQUIRED MODULES
# ==========================================================

import json
from urllib.request import urlopen
from urllib.parse import urlencode
from urllib.error import HTTPError, URLError


# ==========================================================
# SECTION 2: API URLS AND WEATHER CONDITIONS
# ==========================================================

GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
WEATHER_URL = "https://api.open-meteo.com/v1/forecast"

WEATHER_CODES = {
    0: "Clear Sky",
    1: "Mainly Clear",
    2: "Partly Cloudy",
    3: "Overcast",
    45: "Fog",
    48: "Depositing Rime Fog",
    51: "Light Drizzle",
    53: "Moderate Drizzle",
    55: "Dense Drizzle",
    56: "Light Freezing Drizzle",
    57: "Dense Freezing Drizzle",
    61: "Slight Rain",
    63: "Moderate Rain",
    65: "Heavy Rain",
    66: "Light Freezing Rain",
    67: "Heavy Freezing Rain",
    71: "Slight Snowfall",
    73: "Moderate Snowfall",
    75: "Heavy Snowfall",
    77: "Snow Grains",
    80: "Slight Rain Showers",
    81: "Moderate Rain Showers",
    82: "Violent Rain Showers",
    85: "Slight Snow Showers",
    86: "Heavy Snow Showers",
    95: "Thunderstorm",
    96: "Thunderstorm with Hail",
    99: "Thunderstorm with Heavy Hail"
}


# ==========================================================
# SECTION 3: GET CITY COORDINATES
# ==========================================================

def get_coordinates(city):
    """Find the latitude and longitude of a city."""

    parameters = {
        "name": city,
        "count": 5,
        "language": "en",
        "format": "json"
    }

    url = GEOCODING_URL + "?" + urlencode(parameters)

    with urlopen(url, timeout=15) as response:
        data = json.loads(response.read().decode("utf-8"))

    results = data.get("results", [])

    if not results:
        print(f"\nSorry! No location found for '{city}'.")
        return None

    if len(results) == 1:
        return results[0]

    print("\nMultiple locations found:")

    for index, location in enumerate(results, start=1):
        region = location.get("admin1", "Unknown region")
        country = location.get("country", "Unknown country")

        print(
            f"{index}. {location['name']}, "
            f"{region}, {country}"
        )

    while True:
        choice = input(
            "\nChoose the correct location (1-"
            + str(len(results)) + "): "
        ).strip()

        if choice.isdigit():
            choice = int(choice)

            if 1 <= choice <= len(results):
                return results[choice - 1]

        print("Invalid choice. Please try again.")


# ==========================================================
# SECTION 4: FETCH LIVE WEATHER DATA
# ==========================================================

def get_weather(city):
    """Fetch current weather information for a city."""

    location = get_coordinates(city)

    if location is None:
        return None

    parameters = {
        "latitude": location["latitude"],
        "longitude": location["longitude"],
        "current": (
            "temperature_2m,"
            "relative_humidity_2m,"
            "apparent_temperature,"
            "weather_code,"
            "wind_speed_10m"
        ),
        "timezone": "auto"
    }

    url = WEATHER_URL + "?" + urlencode(parameters)

    with urlopen(url, timeout=15) as response:
        data = json.loads(response.read().decode("utf-8"))

    current = data.get("current")

    if not isinstance(current, dict):
        print("Weather information is currently unavailable.")
        return None

    current_units = data.get("current_units", {})

    return {
        "city": location["name"],
        "region": location.get("admin1", ""),
        "country": location.get("country", ""),
        "time": current.get("time", "Unavailable"),
        "temperature": current.get("temperature_2m"),
        "feels_like": current.get("apparent_temperature"),
        "humidity": current.get("relative_humidity_2m"),
        "wind_speed": current.get("wind_speed_10m"),
        "condition": WEATHER_CODES.get(
            current.get("weather_code"),
            "Unknown Weather Condition"
        ),
        "temperature_unit": current_units.get(
            "temperature_2m", "°C"
        ),
        "wind_unit": current_units.get(
            "wind_speed_10m", "km/h"
        )
    }


# ==========================================================
# SECTION 5: DISPLAY WEATHER INFORMATION
# ==========================================================

def display_weather(weather):
    """Display the fetched weather information."""

    if weather is None:
        return

    print("\n================================")
    print("       CURRENT WEATHER")
    print("================================")

    print(
        f"Location       : {weather['city']}, "
        f"{weather['country']}"
    )

    if weather["region"]:
        print(f"Region         : {weather['region']}")

    print(f"Local Time     : {weather['time']}")
    print(f"Condition      : {weather['condition']}")

    print(
        f"Temperature    : {weather['temperature']} "
        f"{weather['temperature_unit']}"
    )

    print(
        f"Feels Like     : {weather['feels_like']} "
        f"{weather['temperature_unit']}"
    )

    print(f"Humidity       : {weather['humidity']} %")

    print(
        f"Wind Speed     : {weather['wind_speed']} "
        f"{weather['wind_unit']}"
    )

    print("================================")


# ==========================================================
# SECTION 6: CHECK WEATHER FOR ONE CITY
# ==========================================================

def check_weather():
    """Ask for a city and display its current weather."""

    city = input("\nEnter city name: ").strip()

    if not city:
        print("City name cannot be empty.")
        return

    try:
        weather = get_weather(city)
        display_weather(weather)

    except HTTPError as error:
        print(f"Weather service returned an HTTP error: {error.code}")

    except (URLError, TimeoutError, OSError):
        print("Unable to connect. Please check your internet connection.")

    except (json.JSONDecodeError, KeyError, TypeError, ValueError):
        print("Could not process the weather data. Please try again.")


# ==========================================================
# SECTION 7: COMPARE WEATHER ACROSS MULTIPLE CITIES
# ==========================================================

def compare_weather():
    """Compare current weather in multiple cities."""

    print("\nEnter city names separated by commas.")
    print("Example: Mumbai, Delhi, Pune")

    city_input = input("\nEnter cities: ").strip()

    if not city_input:
        print("Please enter at least one city.")
        return

    cities = list(dict.fromkeys(
        city.strip()
        for city in city_input.split(",")
        if city.strip()
    ))

    if not cities:
        print("No valid city names entered.")
        return

    if len(cities) > 5:
        print("You can compare a maximum of 5 cities at a time.")
        return

    print("\nFetching weather information...")

    results = []

    for city in cities:

        print(f"\nChecking {city}...")

        try:
            weather = get_weather(city)

            if weather is not None:
                results.append(weather)

        except HTTPError as error:
            print(f"HTTP error while checking {city}: {error.code}")

        except (URLError, TimeoutError, OSError):
            print(f"Could not connect while checking {city}.")

        except (json.JSONDecodeError, KeyError, TypeError, ValueError):
            print(f"Could not process weather data for {city}.")

    if not results:
        print("\nNo weather information could be retrieved.")
        return

    print("\n==============================================")
    print("             WEATHER COMPARISON")
    print("==============================================")

    for weather in results:

        print(f"\nCity          : {weather['city']}, {weather['country']}")
        print(
            f"Temperature   : {weather['temperature']} "
            f"{weather['temperature_unit']}"
        )
        print(
            f"Feels Like    : {weather['feels_like']} "
            f"{weather['temperature_unit']}"
        )
        print(f"Condition     : {weather['condition']}")
        print(f"Humidity      : {weather['humidity']}%")
        print(
            f"Wind Speed    : {weather['wind_speed']} "
            f"{weather['wind_unit']}"
        )

        print("----------------------------------------------")

    print(f"\nCities successfully compared: {len(results)}")


# ==========================================================
# SECTION 8: MAIN PROGRAM
# ==========================================================

def main():
    """Run the Live Weather Check application."""

    print("================================")
    print("       LIVE WEATHER CHECK")
    print("================================")

    while True:

        print("\nChoose an option:")
        print("1. Check weather for a city")
        print("2. Compare multiple cities")
        print("3. Exit")

        choice = input("\nEnter your choice (1-3): ").strip()

        if choice == "1":
            check_weather()

        elif choice == "2":
            compare_weather()

        elif choice == "3":
            print("\nThank you for using Live Weather Check!")
            print("Goodbye!")
            break

        else:
            print("Invalid choice! Please enter 1, 2, or 3.")


# ==========================================================
# SECTION 9: START THE PROGRAM
# ==========================================================

if __name__ == "__main__":
    main()
