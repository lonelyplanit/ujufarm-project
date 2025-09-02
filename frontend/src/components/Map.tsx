import React, { useState, useEffect } from 'react';
import { MapContainer, TileLayer, Marker, Popup, useMapEvents } from 'react-leaflet';
import { Icon } from 'leaflet';
import { LocationInfo } from '../types/location';
import { locationApi } from '../services/api';
import LocationDetailPanel from './LocationDetailPanel';
import 'leaflet/dist/leaflet.css';
import './Map.css';

// Leaflet 마커 아이콘 설정
const customIcon = new Icon({
  iconUrl: 'https://unpkg.com/leaflet@1.7.1/dist/images/marker-icon.png',
  iconSize: [25, 41],
  iconAnchor: [12, 41],
  popupAnchor: [1, -34],
  shadowUrl: 'https://unpkg.com/leaflet@1.7.1/dist/images/marker-shadow.png',
  shadowSize: [41, 41]
});

interface MapClickHandlerProps {
  onLocationSelect: (lat: number, lng: number) => void;
}

const MapClickHandler: React.FC<MapClickHandlerProps> = ({ onLocationSelect }) => {
  useMapEvents({
    click: (e) => {
      const { lat, lng } = e.latlng;
      onLocationSelect(lat, lng);
    },
  });
  return null;
};

const Map: React.FC = () => {
  const [locationInfo, setLocationInfo] = useState<LocationInfo | null>(null);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [selectedPosition, setSelectedPosition] = useState<[number, number] | null>(null);

  // 한국 중심 좌표 (서울)
  const defaultCenter: [number, number] = [37.5665, 126.9780];

  const handleLocationSelect = async (lat: number, lng: number) => {
    setSelectedPosition([lat, lng]);
    setIsLoading(true);
    setError(null);

    try {
      const data = await locationApi.getLocationInfoByParams(lat, lng);
      setLocationInfo(data);
    } catch (err) {
      console.error('위치 정보 조회 실패:', err);
      setError('위치 정보를 불러오는데 실패했습니다. 다시 시도해주세요.');
      setLocationInfo(null);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="map-container">
      <div className="map-wrapper">
        <MapContainer
          center={defaultCenter}
          zoom={13}
          style={{ height: '70vh', width: '100%' }}
        >
          <TileLayer
            attribution='&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors'
            url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
          />
          
          <MapClickHandler onLocationSelect={handleLocationSelect} />
          
          {selectedPosition && (
            <Marker position={selectedPosition} icon={customIcon}>
              <Popup>
                <div>
                  <strong>선택된 위치</strong><br />
                  위도: {selectedPosition[0].toFixed(6)}<br />
                  경도: {selectedPosition[1].toFixed(6)}
                </div>
              </Popup>
            </Marker>
          )}
        </MapContainer>
      </div>
      
      <LocationDetailPanel
        locationInfo={locationInfo}
        isLoading={isLoading}
        error={error}
      />
    </div>
  );
};

export default Map;

