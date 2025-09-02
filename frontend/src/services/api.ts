import axios from 'axios';
import { LocationInfo } from '../types/location';

const client = axios.create({
  baseURL: '/api/v1',
});

export const locationApi = {
  async getLocationInfoByParams(latitude: number, longitude: number): Promise<LocationInfo> {
    const { data } = await client.get<LocationInfo>('/location-info', {
      params: { latitude, longitude },
    });
    return data;
  },

  async getLocationInfo(body: { latitude: number; longitude: number }): Promise<LocationInfo> {
    const { data } = await client.post<LocationInfo>('/location-info', body);
    return data;
  },
};


