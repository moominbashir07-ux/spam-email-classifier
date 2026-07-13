import React from 'react';

interface EmptyStateProps {
  message: string;
  icon: React.ReactNode;
}

export const EmptyState: React.FC<EmptyStateProps> = ({ message, icon }) => {
  return (
    <div className="flex flex-col items-center justify-center h-64 text-zinc-600 border border-dashed border-white/10 rounded-xl bg-black/20">
      <div className="mb-4 opacity-20">{icon}</div>
      <p>{message}</p>
    </div>
  );
};
