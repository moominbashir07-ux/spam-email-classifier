import React from 'react';

interface ProbabilityBarProps {
  probability: number;
  label: string;
  colorClass: string;
}

export const ProbabilityBar: React.FC<ProbabilityBarProps> = ({ probability, label, colorClass }) => {
  return (
    <div className="bg-black/40 border border-white/5 rounded-xl p-4">
      <div className="text-zinc-500 text-sm mb-2">{label}</div>
      <div className="text-xl font-mono text-white">{(probability * 100).toFixed(2)}%</div>
      <div className="w-full h-1 bg-white/10 rounded-full mt-2 overflow-hidden">
        <div className={`h-full ${colorClass}`} style={{ width: `${probability * 100}%` }} />
      </div>
    </div>
  );
};
