import api from './api';
import { HealthResponse } from '../types/prediction';

export const healthService = {
  getHealth: async (): Promise<HealthResponse> => {
    const { data } = await api.get('/health');
    return data;
  }
};
