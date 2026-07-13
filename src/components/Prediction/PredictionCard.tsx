import React from 'react';
import { motion } from 'motion/react';
import { ShieldCheck, ShieldAlert, Zap } from 'lucide-react';
import { ConfidenceMeter } from './ConfidenceMeter';
import { ProbabilityBar } from './ProbabilityBar';

interface PredictionCardProps {
  prediction: {
    prediction_label: string;
    confidence_score: number;
    spam_probability: number;
    entropy_score: number;
    latency_ms: number;
  };
}

export const PredictionCard: React.FC<PredictionCardProps> = ({ prediction }) => {
  const isSpam = prediction.prediction_label === 'Spam';

  return (
    <motion.div 
      initial={{ opacity: 0, scale: 0.95 }}
      animate={{ opacity: 1, scale: 1 }}
      className="flex flex-col gap-6"
    >
      <div className={`p-6 rounded-xl flex items-center gap-4 ${isSpam ? 'bg-red-500/10 border border-red-500/20' : 'bg-emerald-500/10 border border-emerald-500/20'}`}>
        <div className={`p-3 rounded-full ${isSpam ? 'bg-red-500/20 text-red-400' : 'bg-emerald-500/20 text-emerald-400'}`}>
          {isSpam ? <ShieldAlert className="w-8 h-8" /> : <ShieldCheck className="w-8 h-8" />}
        </div>
        <div>
          <div className="text-sm text-zinc-400 uppercase tracking-wider font-bold mb-1">Classification</div>
          <div className={`text-3xl font-black ${isSpam ? 'text-red-400' : 'text-emerald-400'}`}>
            {prediction.prediction_label}
          </div>
        </div>
      </div>

      <div className="grid grid-cols-2 gap-4">
        <ConfidenceMeter score={prediction.confidence_score} />
        <div className="bg-black/40 border border-white/5 rounded-xl p-4">
          <div className="flex items-center gap-2 text-zinc-500 text-sm mb-2">
            <Zap className="w-4 h-4" /> Latency
          </div>
          <div className="text-2xl font-mono text-white">{prediction.latency_ms.toFixed(1)} ms</div>
        </div>
        <ProbabilityBar probability={prediction.spam_probability} label="Spam Probability" colorClass="bg-[#ff7a2f]" />
        <ProbabilityBar probability={prediction.entropy_score} label="Entropy Score" colorClass="bg-[#2563eb]" />
      </div>
    </motion.div>
  );
};
