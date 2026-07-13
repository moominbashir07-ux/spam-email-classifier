import React, { createContext, useContext } from 'react';
import { PredictionResponse } from '../types/prediction';
import { usePredictionHistory } from '../hooks/usePredictionHistory';

interface PredictionContextState {
  history: PredictionResponse[];
  addPrediction: (prediction: PredictionResponse) => void;
  clearHistory: () => void;
}

const PredictionContext = createContext<PredictionContextState | undefined>(undefined);

export const PredictionProvider: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const predictionHistory = usePredictionHistory();

  return (
    <PredictionContext.Provider value={predictionHistory}>
      {children}
    </PredictionContext.Provider>
  );
};

export const usePredictionContext = () => {
  const context = useContext(PredictionContext);
  if (context === undefined) {
    throw new Error('usePredictionContext must be used within a PredictionProvider');
  }
  return context;
};
