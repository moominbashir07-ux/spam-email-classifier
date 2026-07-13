import React from 'react';
import { QueryClient, QueryClientProvider } from '@tanstack/react-query';
import { PredictionProvider } from '../contexts/PredictionContext';
import { HealthProvider } from '../contexts/HealthContext';
import { MetricsProvider } from '../contexts/MetricsContext';
import { ToastProvider } from '../components/Notifications/ToastProvider';
import { ErrorBoundary } from '../components/ErrorBoundary';

const queryClient = new QueryClient({
  defaultOptions: {
    queries: {
      retry: 2,
      refetchOnWindowFocus: false,
      staleTime: 5000,
    },
  },
});

export const AppProviders: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  return (
    <ErrorBoundary>
      <QueryClientProvider client={queryClient}>
        <ToastProvider>
          <HealthProvider>
            <MetricsProvider>
              <PredictionProvider>
                {children}
              </PredictionProvider>
            </MetricsProvider>
          </HealthProvider>
        </ToastProvider>
      </QueryClientProvider>
    </ErrorBoundary>
  );
};
