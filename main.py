import pandas as pd
import requests 
import matplotlib.pyplot as plt
import sys


def get_coordinates(city, country):
    url = "https://data.opendatasoft.com/api/explore/v2.1/catalog/datasets/geonames-postal-code@public/records"
    params = {
        "limit": 20,
        "where": f'place_name="{city}" and country_code="{country}"'
    }
    response = requests.get(url, params=params)
    response.raise_for_status()

    if response.json()["total_count"] == 0:
        print("Город не найден")
        sys.exit()

    # try exept 

    return response.json()['results'][0]["latitude"], response.json()['results'][0]["latitude"]


def get_temperature(latitude, longitude, start_date, end_date):
    url = "https://archive-api.open-meteo.com/v1/archive"
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "start_date": start_date,
        "end_date": end_date,
        "hourly": "temperature_2m",
    }

    response = requests.get(url, params=params)
    response.raise_for_status()

    df = pd.DataFrame({
            "Дата": pd.to_datetime(response.json()["hourly"]["time"]),
            "Температура": response.json()["hourly"]["temperature_2m"]
        })

    return df


def get_graph_temperature(df_weather, city_name):
    plt.plot(df_weather["Дата"], df_weather["Температура"])
    plt.xlabel('Даты')
    plt.ylabel('Температуры (°C)')
    plt.title(f'График температуры в городе {city_name}')
    plt.show()


def main():
    city_name = "Minsk"
    country_code = "BY"
    start_date = "2025-10-01"
    end_date = "2025-10-07"

    latitude, longitude = get_coordinates(city_name, country_code)
    df_weather = get_temperature(latitude, longitude, start_date, end_date)
    get_graph_temperature(df_weather, city_name)


if __name__ == "__main__":
    main()