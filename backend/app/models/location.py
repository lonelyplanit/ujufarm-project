from typing import Optional, List
from pydantic import BaseModel, Field


class LocationRequest(BaseModel):
    """위치 정보 요청 모델"""
    latitude: float = Field(..., ge=-90, le=90, description="위도")
    longitude: float = Field(..., ge=-180, le=180, description="경도")


class AdministrativeInfo(BaseModel):
    """행정구역 정보"""
    address: Optional[str] = None
    city: Optional[str] = None
    district: Optional[str] = None
    region: Optional[str] = None
    country: Optional[str] = None


class WeatherInfo(BaseModel):
    """날씨 정보"""
    temperature: Optional[float] = None
    humidity: Optional[int] = None
    pressure: Optional[int] = None
    wind_speed: Optional[float] = None
    wind_direction: Optional[int] = None
    description: Optional[str] = None
    icon: Optional[str] = None


class ElevationInfo(BaseModel):
    """고도 정보"""
    elevation: Optional[float] = None
    resolution: Optional[float] = None


class AirQualityInfo(BaseModel):
    """대기질 정보"""
    aqi: Optional[int] = None
    pm2_5: Optional[float] = None
    pm10: Optional[float] = None
    o3: Optional[float] = None
    no2: Optional[float] = None
    so2: Optional[float] = None
    co: Optional[float] = None


class LocationInfo(BaseModel):
    """통합 위치 정보 응답 모델"""
    latitude: float
    longitude: float
    administrative: AdministrativeInfo
    weather: WeatherInfo
    elevation: ElevationInfo
    air_quality: AirQualityInfo
    timestamp: Optional[str] = None


class ErrorResponse(BaseModel):
    """에러 응답 모델"""
    error: str
    message: str
    details: Optional[dict] = None

