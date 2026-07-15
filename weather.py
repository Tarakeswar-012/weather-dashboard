import requests
from config import GEOCODING_URL, WEATHER_URL, TIMEOUT

def get_coordinates(city):
  params={
    "name": city,
    "count": 1
  }
  
  response=requests.get(GEOCODING_URL, params=params, timeout=TIMEOUT)
  
  response.raise_for_status()
  
  data=response.json()
  
  if "results" not in data:
    return None, None
  
  city_data = data['results'][0]
  
  latitude = city_data["latitude"]
  longitude = city_data["longitude"]
  
  return latitude, longitude
def get_weather(latitude, longitude):
  params={
    "latitude": latitude,
    "longitude": longitude,
    "current": "temperature_2m,relative_humidity_2m,apparent_temperature,pressure_msl,wind_speed_10m,weather_code"
    
  }
  
  response=requests.get(WEATHER_URL, params=params, timeout=TIMEOUT)
  

  
  response.raise_for_status()
  
  data=response.json()
  
  return data["current"]
