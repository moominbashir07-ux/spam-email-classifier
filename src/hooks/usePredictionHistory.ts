import { useState, useEffect } from 'react';
import { PredictionResponse } from '../types/prediction';

export const usePredictionHistory = () => {
  const [history, setHistory] = useState<PredictionResponse[]>([]);

  useEffect(() => {
    try {
      const stored = localStorage.getItem('spamshield_history');
      if (stored) {
        setHistory(JSON.parse(stored));
      }
    } catch (e) {
      console.error('Failed to load history', e);
    }
  }, []);

  const addPrediction = (prediction: PredictionResponse) => {
    setHistory((prev) => {
      const newHistory = [prediction, ...prev].slice(0, 100);
      localStorage.setItem('spamshield_history', JSON.stringify(newHistory));
      return newHistory;
    });
  };

  const clearHistory = () => {
    setHistory([]);
    localStorage.removeItem('spamshield_history');
  };

  return { history, addPrediction, clearHistory };
};
