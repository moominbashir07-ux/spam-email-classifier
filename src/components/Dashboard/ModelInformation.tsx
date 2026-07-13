import React from 'react';
import { GlassCard } from '../Common/GlassCard';
import { Cpu } from 'lucide-react';

interface ModelInformationProps {
  version: string;
}

export const ModelInformation: React.FC<ModelInformationProps> = ({ version }) => {
  return (
    <GlassCard className="p-6 flex items-center justify-between">
      <div>
        <p className="text-zinc-500 text-sm font-medium mb-1">Model Version</p>
        <h4 className="text-2xl font-black text-white tracking-tight">{version}</h4>
      </div>
      <div className="p-4 rounded-xl bg-white/5 text-zinc-400">
        <Cpu className="w-6 h-6" />
      </div>
    </GlassCard>
  );
};
