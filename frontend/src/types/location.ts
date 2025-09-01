export interface AdministrativeInfo {
  address?: string;
  city?: string;
  district?: string;
  region?: string;
  country?: string;
}

export interface WeatherInfo {
  temperature?: number;
  humidity?: number;
  pressure?: number;
  wind_speed?: number;
  wind_direction?: number;
  description?: string;
  icon?: string;
}

export interface ElevationInfo {
  elevation?: number;
  resolution?: number;
}

export interface AirQualityInfo {
  aqi?: number;
  pm2_5?: number;
  pm10?: number;
  o3?: number;
  no2?: number;
  so2?: number;
  co?: number;
}

export interface LocationInfo {
  latitude: number;
  longitude: number;
  administrative: AdministrativeInfo;
  weather: WeatherInfo;
  elevation: ElevationInfo;
  air_quality: AirQualityInfo;
  timestamp?: string;
}

export interface LocationRequest {
  latitude: number;
  longitude: number;
}
