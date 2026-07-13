import React from 'react';
import { AlertCircle } from 'lucide-react';

interface ErrorStateProps {
  message: string;
}

export const ErrorState: React.FC<ErrorStateProps> = ({ message }) => {
  return (
    <div className="flex flex-col items-center justify-center p-6 text-red-400 border border-red-500/20 rounded-xl bg-red-500/10">
      <AlertCircle className="w-8 h-8 mb-2" />
      <p>{message}</p>
    </div>
  );
};
