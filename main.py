from weather import get_coordinates, get_weather
from utils import (
    get_weather_description,
    save_history,
    setup_logger,
    log_search,
)
import json
from pathlib import Path


def display_weather(city, weather):
    description = get_weather_description(weather["weather_code"])

    print("\n" + "=" * 50)
    print("             WEATHER DASHBOARD")
    print("=" * 50)

    print(f"City              : {city.title()}")
    print(f"Temperature       : {weather['temperature_2m']} °C")
    print(f"Feels Like        : {weather['apparent_temperature']} °C")
    print(f"Humidity          : {weather['relative_humidity_2m']} %")
    print(f"Pressure          : {weather['pressure_msl']} hPa")
    print(f"Wind Speed        : {weather['wind_speed_10m']} km/h")
    print(f"Weather           : {description}")

    print("=" * 50)


def show_history():
    history_file = Path("data/history.json")

    if not history_file.exists():
        print("\nNo history found.\n")
        return

    with open(history_file, "r", encoding="utf-8") as file:
        history = json.load(file)

    print("\n========== SEARCH HISTORY ==========\n")

    for index, item in enumerate(history, start=1):
        print(f"{index}. {item['time']}")
        print(f"   City : {item['city'].title()}")
        print(f"   Temp : {item['temperature']} °C")
        print(f"   Humidity : {item['humidity']} %")
        print()


def search_weather():
    city = input("\nEnter city name: ").strip()

    latitude, longitude = get_coordinates(city)

    if latitude is None:
        print("\nCity not found.\n")
        return

    weather = get_weather(latitude, longitude)

    save_history(city, weather)
    log_search(city, weather)

    display_weather(city, weather)


def main():

    setup_logger()

    while True:

        print("\n========== WEATHER DASHBOARD ==========")
        print("1. Search Weather")
        print("2. View Search History")
        print("3. Exit")

        choice = input("\nChoose an option: ").strip()

        if choice == "1":
            search_weather()

        elif choice == "2":
            show_history()

        elif choice == "3":
            print("\nThank you for using Weather Dashboard.")
            break

        else:
            print("\nInvalid choice.")


if __name__ == "__main__":
    main()