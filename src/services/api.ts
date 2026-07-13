import axios from 'axios';
import { PredictionResponse, BatchPredictionResponse, HealthResponse, MetricsResponse } from '../types/prediction';

const isDev = import.meta.env.DEV;
const api = axios.create({
  baseURL: import.meta.env.VITE_API_URL || (isDev ? 'http://localhost:8000/api/v1' : '/api/v1'),
  headers: {
    'Content-Type': 'application/json',
  },
});

export const predictEmail = async (text: string): Promise<PredictionResponse> => {
  const { data } = await api.post('/predict', { text });
  return data;
};

export const predictBatch = async (texts: string[]): Promise<BatchPredictionResponse> => {
  const { data } = await api.post('/predict/batch', { texts });
  return data;
};

export const getHealth = async (): Promise<HealthResponse> => {
  const { data } = await api.get('/health');
  return data;
};

export const getMetrics = async (): Promise<MetricsResponse> => {
  const { data } = await api.get('/metrics');
  return data;
};

export default api;
