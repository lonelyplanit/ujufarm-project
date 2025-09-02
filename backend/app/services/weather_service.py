import httpx
from typing import Optional, Dict, Any
from app.core.config import settings
from app.models.location import WeatherInfo, AirQualityInfo


class WeatherService:
    """OpenWeather API 서비스"""
    
    def __init__(self):
        self.api_key = settings.openweather_api_key
        self.weather_url = "https://api.openweathermap.org/data/2.5/weather"
        self.air_quality_url = "http://api.openweathermap.org/data/2.5/air_pollution"
    
    async def get_weather_info(self, latitude: float, longitude: float) -> WeatherInfo:
        """날씨 정보 조회"""
        try:
            async with httpx.AsyncClient() as client:
                params = {
                    "lat": latitude,
                    "lon": longitude,
                    "appid": self.api_key,
                    "units": "metric",
                    "lang": "kr"
                }
                
                response = await client.get(
                    self.weather_url,
                    params=params,
                    timeout=10.0
                )
                response.raise_for_status()
                
                data = response.json()
                
                return WeatherInfo(
                    temperature=data.get("main", {}).get("temp"),
                    humidity=data.get("main", {}).get("humidity"),
                    pressure=data.get("main", {}).get("pressure"),
                    wind_speed=data.get("wind", {}).get("speed"),
                    wind_direction=data.get("wind", {}).get("deg"),
                    description=data.get("weather", [{}])[0].get("description"),
                    icon=data.get("weather", [{}])[0].get("icon")
                )
                
        except httpx.HTTPStatusError as e:
            print(f"OpenWeather API HTTP 에러: {e}")
            return WeatherInfo()
        except Exception as e:
            print(f"OpenWeather API 에러: {e}")
            return WeatherInfo()
    
    async def get_air_quality_info(self, latitude: float, longitude: float) -> AirQualityInfo:
        """대기질 정보 조회"""
        try:
            async with httpx.AsyncClient() as client:
                params = {
                    "lat": latitude,
                    "lon": longitude,
                    "appid": self.api_key
                }
                
                response = await client.get(
                    self.air_quality_url,
                    params=params,
                    timeout=10.0
                )
                response.raise_for_status()
                
                data = response.json()
                
                if data.get("list"):
                    air_data = data["list"][0]
                    components = air_data.get("components", {})
                    
                    return AirQualityInfo(
                        aqi=air_data.get("main", {}).get("aqi"),
                        pm2_5=components.get("pm2_5"),
                        pm10=components.get("pm10"),
                        o3=components.get("o3"),
                        no2=components.get("no2"),
                        so2=components.get("so2"),
                        co=components.get("co")
                    )
                
                return AirQualityInfo()
                
        except httpx.HTTPStatusError as e:
            print(f"OpenWeather Air Quality API HTTP 에러: {e}")
            return AirQualityInfo()
        except Exception as e:
            print(f"OpenWeather Air Quality API 에러: {e}")
            return AirQualityInfo()

