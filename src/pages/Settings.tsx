import React, { useState, useEffect } from 'react';
import { PageContainer } from '../components/Layout/PageContainer';
import { SectionTitle } from '../components/Common/SectionTitle';
import { GlassCard } from '../components/Common/GlassCard';
import { AnimatedButton } from '../components/Common/AnimatedButton';
import { useToast } from '../components/Notifications/ToastProvider';

export const Settings = () => {
  const { addToast } = useToast();
  
  const [threshold, setThreshold] = useState<number>(50);
  const [telemetry, setTelemetry] = useState<boolean>(true);
  const [cache, setCache] = useState<boolean>(true);

  // Load configuration from localStorage on mount
  useEffect(() => {
    try {
      const savedThreshold = localStorage.getItem('spamshield_settings_threshold');
      if (savedThreshold) setThreshold(Number(savedThreshold));

      const savedTelemetry = localStorage.getItem('spamshield_settings_telemetry');
      if (savedTelemetry) setTelemetry(savedTelemetry === 'true');

      const savedCache = localStorage.getItem('spamshield_settings_cache');
      if (savedCache) setCache(savedCache === 'true');
    } catch (e) {
      console.error('Failed to load settings from localStorage', e);
    }
  }, []);

  const handleSave = () => {
    try {
      localStorage.setItem('spamshield_settings_threshold', String(threshold));
      localStorage.setItem('spamshield_settings_telemetry', String(telemetry));
      localStorage.setItem('spamshield_settings_cache', String(cache));
      addToast('Configuration saved successfully', 'success');
    } catch (e) {
      console.error('Failed to save settings', e);
      addToast('Failed to save settings', 'error');
    }
  };

  return (
    <PageContainer>
      <div className="max-w-4xl mx-auto px-6 py-12 flex flex-col gap-8">
        <SectionTitle 
          title="Settings" 
          subtitle="Configure system parameters and API preferences."
        />
        <GlassCard className="p-8 flex flex-col gap-6">
          <div className="flex flex-col gap-2">
            <label className="text-white font-medium">Confidence Threshold ({threshold}%)</label>
            <input 
              type="range" 
              min="0" 
              max="100" 
              value={threshold}
              onChange={(e) => setThreshold(Number(e.target.value))}
              className="w-full accent-[#ff7a2f] bg-white/10 rounded-full appearance-none h-2 cursor-pointer"
            />
            <div className="flex justify-between text-xs text-zinc-500 font-mono mt-1">
              <span>Conservative (High FP)</span>
              <span>Balanced</span>
              <span>Aggressive (High FN)</span>
            </div>
          </div>

          <div className="border-t border-white/5 pt-6 flex flex-col gap-4">
            <label className="flex items-center gap-3 text-white cursor-pointer group">
              <input
                type="checkbox"
                checked={telemetry}
                onChange={(e) => setTelemetry(e.target.checked)}
                className="sr-only"
              />
              <div className={`w-5 h-5 rounded border flex items-center justify-center transition-colors ${
                telemetry ? 'border-[#2563eb] bg-[#2563eb]/10' : 'border-white/20 bg-white/5 group-hover:border-[#2563eb]'
              }`}>
                {telemetry && <div className="w-3 h-3 bg-[#2563eb] rounded-sm" />}
              </div>
              Enable Telemetry Streaming
            </label>

            <label className="flex items-center gap-3 text-white cursor-pointer group">
              <input
                type="checkbox"
                checked={cache}
                onChange={(e) => setCache(e.target.checked)}
                className="sr-only"
              />
              <div className={`w-5 h-5 rounded border flex items-center justify-center transition-colors ${
                cache ? 'border-[#ff7a2f] bg-[#ff7a2f]/10' : 'border-white/20 bg-white/5 group-hover:border-[#ff7a2f]'
              }`}>
                {cache && <div className="w-3 h-3 bg-[#ff7a2f] rounded-sm" />}
              </div>
              Enable Local Cache
            </label>
          </div>

          <div className="border-t border-white/5 pt-6 flex justify-end">
             <AnimatedButton onClick={handleSave} variant="primary">
               Save Configuration
             </AnimatedButton>
          </div>
        </GlassCard>
      </div>
    </PageContainer>
  );
};
