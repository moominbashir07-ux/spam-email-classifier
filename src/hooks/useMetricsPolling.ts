import { useQuery } from '@tanstack/react-query';
import { metricsService } from '../services/metricsService';

export const useMetricsPolling = (interval = 10000) => {
  return useQuery({
    queryKey: ['metrics-polling'],
    queryFn: metricsService.getMetrics,
    refetchInterval: interval,
    refetchOnWindowFocus: true,
  });
};
