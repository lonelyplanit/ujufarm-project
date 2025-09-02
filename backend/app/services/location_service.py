import asyncio
from datetime import datetime
from typing import Optional
from app.models.location import LocationInfo, AdministrativeInfo, WeatherInfo, ElevationInfo, AirQualityInfo
from app.services.kakao_service import KakaoService
from app.services.nominatim_service import NominatimService
from app.services.weather_service import WeatherService
from app.services.elevation_service import ElevationService


class LocationService:
    """통합 위치 정보 서비스"""
    
    def __init__(self):
        self.kakao_service = KakaoService()
        self.nominatim_service = NominatimService()
        self.weather_service = WeatherService()
        self.elevation_service = ElevationService()
    
    async def get_location_info(self, latitude: float, longitude: float) -> LocationInfo:
        """위치 정보 통합 조회"""
        try:
            # 모든 API 호출을 병렬로 실행
            tasks = [
                self.nominatim_service.get_administrative_info(latitude, longitude),
                self.weather_service.get_weather_info(latitude, longitude),
                self.elevation_service.get_elevation_info(latitude, longitude),
                self.weather_service.get_air_quality_info(latitude, longitude)
            ]
            
            # 병렬 실행으로 성능 최적화
            results = await asyncio.gather(*tasks, return_exceptions=True)
            
            # 결과 처리
            # Nominatim 실패 시 Kakao로 폴백
            if isinstance(results[0], Exception):
                try:
                    administrative = await self.kakao_service.get_administrative_info(latitude, longitude)
                except Exception:
                    administrative = AdministrativeInfo()
            else:
                administrative = results[0]
            weather = results[1] if not isinstance(results[1], Exception) else WeatherInfo()
            elevation = results[2] if not isinstance(results[2], Exception) else ElevationInfo()
            air_quality = results[3] if not isinstance(results[3], Exception) else AirQualityInfo()
            
            return LocationInfo(
                latitude=latitude,
                longitude=longitude,
                administrative=administrative,
                weather=weather,
                elevation=elevation,
                air_quality=air_quality,
                timestamp=datetime.now().isoformat()
            )
            
        except Exception as e:
            print(f"위치 정보 조회 에러: {e}")
            # 에러 발생 시에도 기본 구조 반환
            return LocationInfo(
                latitude=latitude,
                longitude=longitude,
                administrative=AdministrativeInfo(),
                weather=WeatherInfo(),
                elevation=ElevationInfo(),
                air_quality=AirQualityInfo(),
                timestamp=datetime.now().isoformat()
            )

