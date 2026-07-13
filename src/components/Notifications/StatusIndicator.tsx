import React from 'react';
import { cn } from '../../utils';

interface StatusIndicatorProps {
  status: 'online' | 'degraded' | 'offline';
  label?: string;
}

export const StatusIndicator: React.FC<StatusIndicatorProps> = ({ status, label }) => {
  return (
    <div className="flex items-center gap-2">
      <div className="relative flex items-center justify-center w-3 h-3">
        {status === 'online' && (
          <>
            <span className="absolute inline-flex w-full h-full rounded-full opacity-75 animate-ping bg-emerald-400" />
            <span className="relative inline-flex w-2 h-2 rounded-full bg-emerald-500" />
          </>
        )}
        {status === 'degraded' && (
          <>
            <span className="absolute inline-flex w-full h-full rounded-full opacity-75 animate-ping bg-amber-400" />
            <span className="relative inline-flex w-2 h-2 rounded-full bg-amber-500" />
          </>
        )}
        {status === 'offline' && (
          <span className="relative inline-flex w-2 h-2 rounded-full bg-red-500" />
        )}
      </div>
      {label && <span className="text-sm font-medium text-zinc-400">{label}</span>}
    </div>
  );
};
