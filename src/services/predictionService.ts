import api from './api';
import { PredictionResponse, BatchPredictionResponse } from '../types/prediction';

export const predictionService = {
  predict: async (text: string): Promise<PredictionResponse> => {
    const { data } = await api.post('/predict', { text });
    return data;
  },
  predictBatch: async (texts: string[]): Promise<BatchPredictionResponse> => {
    const { data } = await api.post('/predict/batch', { texts });
    return data;
  }
};
