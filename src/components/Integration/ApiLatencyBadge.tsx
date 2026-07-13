import React from 'react';
import { useMetricsContext } from '../../contexts/MetricsContext';
import { Activity } from 'lucide-react';

export const ApiLatencyBadge = () => {
  const { metrics, isLoading, isError } = useMetricsContext();

  if (isLoading || isError || !metrics) return null;

  const latency = metrics.average_latency_ms;
  const isHigh = latency > 100;

  return (
    <div className={`flex items-center gap-2 text-xs font-mono px-2 py-1 rounded border ${isHigh ? 'border-amber-500/30 text-amber-400 bg-amber-500/10' : 'border-emerald-500/30 text-emerald-400 bg-emerald-500/10'}`}>
      <Activity className="w-3 h-3" />
      {latency.toFixed(1)}ms API Latency
    </div>
  );
};
