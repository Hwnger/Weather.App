from dotenv import load_dotenv
from pprint import pprint
import requests
import os
from datetime import datetime, timedelta

load_dotenv()

def get_current_weather(city="Hà Nội"):
    request_url = f'https://api.openweathermap.org/data/2.5/weather?appid={os.getenv("OPENWEATHER_API_KEY")}&q={city}&units=metric&lang=vi'
    
    weather_data = requests.get(request_url).json()
    
    return weather_data

def get_24h_forecast(city="Hà Nội"):
    request_url = f'https://api.openweathermap.org/data/2.5/forecast?appid={os.getenv("OPENWEATHER_API_KEY")}&q={city}&units=metric&lang=vi'
    
    forecast_data=requests.get(request_url).json()
    
    hourly_forecast = []
        
    for item in forecast_data['list'][:8]:
        hourly_forecast.append({
            'time': datetime.fromtimestamp(item['dt']).strftime('%H:%M'),
            'temp': f"{item['main']['temp']:.1f}",
            'feels_like': f"{item['main']['feels_like']:.1f}",
            'status': item['weather'][0]['description'].capitalize(),
            'icon': get_weather_icon(item['weather'][0]['main'])
        })    
        
    return {
            'cod': '200',
            'city': forecast_data['city'],
            'hourly_forecast': hourly_forecast
        }
    
def get_weather_icon(weather_main):
    icon_map = {
        'Clear': '☀️',
        'Clouds': '☁️',
        'Rain': '🌧️',
        'Drizzle': '🌦️',
        'Thunderstorm': '⛈️',
        'Snow': '❄️',
        'Mist': '🌫️',
        'Fog': '🌫️',
        'Haze': '🌫️'
    }
    return icon_map.get(weather_main, '🌤️')

if __name__ == "__main__":
    print('\n*** Get Current Weather Conditions ***\n')
    
    city=input("\n Please Enter a city name: ").strip()
    
    if not city:
        city = "Hà Nội"
    
    weather_data=get_current_weather(city)
    forecast_data=get_24h_forecast(city)
    
    print("\n")
    pprint(weather_data)
    
    print('\n*** Get 24h Forecast ***\n')
    pprint(forecast_data)