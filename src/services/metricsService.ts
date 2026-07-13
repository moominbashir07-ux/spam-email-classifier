import api from './api';
import { MetricsResponse } from '../types/prediction';

export const metricsService = {
  getMetrics: async (): Promise<MetricsResponse> => {
    const { data } = await api.get('/metrics');
    return data;
  }
};
