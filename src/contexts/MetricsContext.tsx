import React, { createContext, useContext } from 'react';
import { MetricsResponse } from '../types/prediction';
import { useMetricsPolling } from '../hooks/useMetricsPolling';

interface MetricsContextState {
  metrics: MetricsResponse | undefined;
  isLoading: boolean;
  isError: boolean;
  error: Error | null;
}

const MetricsContext = createContext<MetricsContextState | undefined>(undefined);

export const MetricsProvider: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const { data, isLoading, isError, error } = useMetricsPolling();

  return (
    <MetricsContext.Provider value={{ metrics: data, isLoading, isError, error }}>
      {children}
    </MetricsContext.Provider>
  );
};

export const useMetricsContext = () => {
  const context = useContext(MetricsContext);
  if (context === undefined) {
    throw new Error('useMetricsContext must be used within a MetricsProvider');
  }
  return context;
};
