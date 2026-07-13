import { useMutation, useQuery } from '@tanstack/react-query';
import { predictEmail, predictBatch, getHealth, getMetrics } from '../services/api';

export const usePredictEmail = () => {
  return useMutation({
    mutationFn: (text: string) => predictEmail(text),
  });
};

export const usePredictBatch = () => {
  return useMutation({
    mutationFn: (texts: string[]) => predictBatch(texts),
  });
};

export const useHealth = () => {
  return useQuery({
    queryKey: ['health'],
    queryFn: getHealth,
    refetchInterval: 30000, // Poll every 30s
  });
};

export const useMetrics = () => {
  return useQuery({
    queryKey: ['metrics'],
    queryFn: getMetrics,
    refetchInterval: 10000, // Poll every 10s
  });
};
