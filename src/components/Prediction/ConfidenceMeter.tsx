import React from 'react';
import { Activity } from 'lucide-react';

interface ConfidenceMeterProps {
  score: number;
}

export const ConfidenceMeter: React.FC<ConfidenceMeterProps> = ({ score }) => {
  return (
    <div className="bg-black/40 border border-white/5 rounded-xl p-4">
      <div className="flex items-center gap-2 text-zinc-500 text-sm mb-2">
        <Activity className="w-4 h-4" /> Confidence
      </div>
      <div className="text-2xl font-mono text-white">{(score * 100).toFixed(1)}%</div>
    </div>
  );
};
