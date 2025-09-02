import React from 'react';
import { LocationInfo } from '../types/location';
import './LocationDetailPanel.css';

interface LocationDetailPanelProps {
  locationInfo: LocationInfo | null;
  isLoading: boolean;
  error: string | null;
}

const LocationDetailPanel: React.FC<LocationDetailPanelProps> = ({
  locationInfo,
  isLoading,
  error
}) => {
  if (isLoading) {
    return (
      <div className="location-detail-panel">
        <div className="loading">데이터를 불러오는 중...</div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="location-detail-panel">
        <div className="error">오류: {error}</div>
      </div>
    );
  }

  if (!locationInfo) {
    return (
      <div className="location-detail-panel">
        <div className="no-data">지도에서 위치를 클릭하여 정보를 확인하세요.</div>
      </div>
    );
  }

  const { administrative, weather, elevation, air_quality } = locationInfo;

  return (
    <div className="location-detail-panel">
      <h2>위치 정보</h2>
      
      {/* 행정구역 정보 */}
      <div className="info-section">
        <h3>📍 행정구역</h3>
        <div className="info-grid">
          {administrative.address && <div><strong>주소:</strong> {administrative.address}</div>}
          {administrative.city && <div><strong>시/도:</strong> {administrative.city}</div>}
          {administrative.district && <div><strong>구/군:</strong> {administrative.district}</div>}
          {administrative.region && <div><strong>동/읍/면:</strong> {administrative.region}</div>}
        </div>
      </div>

      {/* 날씨 정보 */}
      <div className="info-section">
        <h3>🌤️ 날씨</h3>
        <div className="info-grid">
          {weather.temperature !== undefined && (
            <div><strong>기온:</strong> {weather.temperature}°C</div>
          )}
          {weather.humidity !== undefined && (
            <div><strong>습도:</strong> {weather.humidity}%</div>
          )}
          {weather.pressure !== undefined && (
            <div><strong>기압:</strong> {weather.pressure} hPa</div>
          )}
          {weather.wind_speed !== undefined && (
            <div><strong>풍속:</strong> {weather.wind_speed} m/s</div>
          )}
          {weather.description && (
            <div><strong>날씨:</strong> {weather.description}</div>
          )}
        </div>
      </div>

      {/* 고도 정보 */}
      <div className="info-section">
        <h3>🏔️ 고도</h3>
        <div className="info-grid">
          {elevation.elevation !== undefined && (
            <div><strong>고도:</strong> {elevation.elevation.toFixed(1)} m</div>
          )}
          {elevation.resolution !== undefined && (
            <div><strong>해상도:</strong> {elevation.resolution.toFixed(1)} m</div>
          )}
        </div>
      </div>

      {/* 대기질 정보 */}
      <div className="info-section">
        <h3>🌬️ 대기질</h3>
        <div className="info-grid">
          {air_quality.aqi !== undefined && (
            <div><strong>AQI:</strong> {air_quality.aqi}</div>
          )}
          {air_quality.pm2_5 !== undefined && (
            <div><strong>PM2.5:</strong> {air_quality.pm2_5} μg/m³</div>
          )}
          {air_quality.pm10 !== undefined && (
            <div><strong>PM10:</strong> {air_quality.pm10} μg/m³</div>
          )}
          {air_quality.o3 !== undefined && (
            <div><strong>오존:</strong> {air_quality.o3} μg/m³</div>
          )}
          {air_quality.no2 !== undefined && (
            <div><strong>이산화질소:</strong> {air_quality.no2} μg/m³</div>
          )}
        </div>
      </div>

      {/* 타임스탬프 */}
      {locationInfo.timestamp && (
        <div className="timestamp">
          <small>조회 시간: {new Date(locationInfo.timestamp).toLocaleString('ko-KR')}</small>
        </div>
      )}
    </div>
  );
};

export default LocationDetailPanel;

