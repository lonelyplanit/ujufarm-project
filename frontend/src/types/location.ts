export interface AdministrativeInfo {
  address?: string | null;
  city?: string | null;
  district?: string | null;
  region?: string | null;
  country?: string | null;
}

export interface WeatherInfo {
  temperature?: number | null;
  humidity?: number | null;
  pressure?: number | null;
  wind_speed?: number | null;
  wind_direction?: number | null;
  description?: string | null;
  icon?: string | null;
}

export interface ElevationInfo {
  elevation?: number | null;
  resolution?: number | null;
}

export interface AirQualityInfo {
  aqi?: number | null;
  pm2_5?: number | null;
  pm10?: number | null;
  o3?: number | null;
  no2?: number | null;
  so2?: number | null;
  co?: number | null;
}

export interface LocationInfo {
  latitude: number;
  longitude: number;
  administrative: AdministrativeInfo;
  weather: WeatherInfo;
  elevation: ElevationInfo;
  air_quality: AirQualityInfo;
  timestamp?: string | null;
}


