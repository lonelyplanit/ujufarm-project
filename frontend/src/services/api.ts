import axios from 'axios';
import { LocationInfo, LocationRequest } from '../types/location';

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000';

const apiClient = axios.create({
  baseURL: API_BASE_URL,
  timeout: 10000,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const locationApi = {
  /**
   * 위치 정보 조회 (POST)
   */
  getLocationInfo: async (request: LocationRequest): Promise<LocationInfo> => {
    try {
      const response = await apiClient.post<LocationInfo>('/api/v1/location-info', request);
      return response.data;
    } catch (error) {
      console.error('위치 정보 조회 실패:', error);
      throw error;
    }
  },

  /**
   * 위치 정보 조회 (GET)
   */
  getLocationInfoByParams: async (latitude: number, longitude: number): Promise<LocationInfo> => {
    try {
      const response = await apiClient.get<LocationInfo>('/api/v1/location-info', {
        params: { latitude, longitude }
      });
      return response.data;
    } catch (error) {
      console.error('위치 정보 조회 실패:', error);
      throw error;
    }
  },

  /**
   * 헬스 체크
   */
  healthCheck: async (): Promise<{ status: string; service: string }> => {
    try {
      const response = await apiClient.get('/api/v1/health');
      return response.data;
    } catch (error) {
      console.error('헬스 체크 실패:', error);
      throw error;
    }
  }
};

export default apiClient;
