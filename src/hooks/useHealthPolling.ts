import { useQuery } from '@tanstack/react-query';
import { healthService } from '../services/healthService';

export const useHealthPolling = (interval = 30000) => {
  return useQuery({
    queryKey: ['health-polling'],
    queryFn: healthService.getHealth,
    refetchInterval: interval,
    refetchOnWindowFocus: true,
  });
};
