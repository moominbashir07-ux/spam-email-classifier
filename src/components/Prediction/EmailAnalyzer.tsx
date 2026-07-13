import React, { useState } from 'react';
import { ShieldCheck } from 'lucide-react';
import { GlassCard } from '../Common/GlassCard';
import { AnimatedButton } from '../Common/AnimatedButton';
import { usePredictEmail } from '../../hooks/usePrediction';
import { PredictionResponse } from '../../types/prediction';
import { LoadingAnimation } from './LoadingAnimation';
import { PredictionCard } from './PredictionCard';
import { EmptyState } from '../Common/EmptyState';
import { usePredictionContext } from '../../contexts/PredictionContext';
import { useToast } from '../Notifications/ToastProvider';

export const EmailAnalyzer = () => {
  const [text, setText] = useState('');
  const [result, setResult] = useState<PredictionResponse | null>(null);
  
  const predictMutation = usePredictEmail();
  const { addPrediction } = usePredictionContext();
  const { addToast } = useToast();

  const handleAnalyze = async () => {
    if (!text.trim()) return;
    try {
      const res = await predictMutation.mutateAsync(text);
      setResult(res);
      addPrediction(res);
      addToast('Analysis completed successfully', 'success');
    } catch (error) {
      console.error(error);
      addToast('Failed to analyze payload. Please try again.', 'error');
    }
  };

  return (
    <div className="grid grid-cols-1 lg:grid-cols-2 gap-8 w-full max-w-6xl mx-auto z-10 relative">
      <GlassCard className="p-6 md:p-8 flex flex-col gap-4">
        <div className="flex justify-between items-center mb-2">
          <h3 className="text-xl font-bold text-white">Input Payload</h3>
          <span className={text.length > 50000 ? "text-red-500 text-sm" : "text-zinc-500 text-sm"}>
            {text.length} / 50000
          </span>
        </div>
        
        <textarea
          value={text}
          onChange={(e) => setText(e.target.value)}
          placeholder="Paste email content here to analyze..."
          className="w-full h-64 bg-black/50 border border-white/10 rounded-xl p-4 text-zinc-300 placeholder-zinc-600 focus:outline-none focus:ring-2 focus:ring-[#2563eb] resize-none transition-all font-mono text-sm"
        />
        
        <div className="flex justify-end mt-2">
          <AnimatedButton 
            onClick={handleAnalyze} 
            disabled={predictMutation.isPending || !text.trim()}
          >
            {predictMutation.isPending ? 'Analyzing...' : 'Run Analysis'}
          </AnimatedButton>
        </div>
      </GlassCard>

      <GlassCard className="p-6 md:p-8" gradient>
        <h3 className="text-xl font-bold text-white mb-6">Analysis Result</h3>
        
        {predictMutation.isPending ? (
          <LoadingAnimation />
        ) : result ? (
          <PredictionCard prediction={result} />
        ) : (
          <EmptyState message="Awaiting payload for analysis." icon={<ShieldCheck className="w-12 h-12" />} />
        )}
      </GlassCard>
    </div>
  );
};
