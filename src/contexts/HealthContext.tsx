import React, { createContext, useContext } from 'react';
import { HealthResponse } from '../types/prediction';
import { useHealthPolling } from '../hooks/useHealthPolling';

interface HealthContextState {
  health: HealthResponse | undefined;
  isLoading: boolean;
  isError: boolean;
  error: Error | null;
}

const HealthContext = createContext<HealthContextState | undefined>(undefined);

export const HealthProvider: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const { data, isLoading, isError, error } = useHealthPolling();

  return (
    <HealthContext.Provider value={{ health: data, isLoading, isError, error }}>
      {children}
    </HealthContext.Provider>
  );
};

export const useHealthContext = () => {
  const context = useContext(HealthContext);
  if (context === undefined) {
    throw new Error('useHealthContext must be used within a HealthProvider');
  }
  return context;
};
