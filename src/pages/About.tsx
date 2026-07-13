import React from 'react';
import { PageContainer } from '../components/Layout/PageContainer';
import { SectionTitle } from '../components/Common/SectionTitle';
import { GlassCard } from '../components/Common/GlassCard';

export const About = () => {
  return (
    <PageContainer>
      <div className="max-w-4xl mx-auto px-6 py-12 flex flex-col gap-8">
        <SectionTitle 
          title="Documentation" 
          subtitle="Architecture and API documentation for SpamShield AI."
        />
        <GlassCard className="p-8 prose prose-invert max-w-none">
          <h2 className="text-2xl font-bold text-white mb-4">Architecture Overview</h2>
          <p className="text-zinc-400 mb-6 leading-relaxed">
            SpamShield AI utilizes a state-of-the-art NLP pipeline featuring TF-IDF vectorization and an optimized LinearSVC inference engine. The backend is powered by FastAPI, providing millisecond latency and robust schema validation via Pydantic v2.
          </p>
          <h3 className="text-xl font-bold text-white mb-4">API Endpoints</h3>
          <ul className="list-disc pl-6 text-zinc-400 flex flex-col gap-2">
            <li><code className="bg-white/10 px-2 py-1 rounded text-sm text-[#ff7a2f]">POST /api/v1/predict</code> - Single text classification</li>
            <li><code className="bg-white/10 px-2 py-1 rounded text-sm text-[#ff7a2f]">POST /api/v1/predict/batch</code> - Batch classification processing</li>
            <li><code className="bg-white/10 px-2 py-1 rounded text-sm text-[#2563eb]">GET /api/v1/health</code> - System status and resource usage</li>
            <li><code className="bg-white/10 px-2 py-1 rounded text-sm text-[#2563eb]">GET /api/v1/metrics</code> - Operational metrics and cache hit ratios</li>
          </ul>
        </GlassCard>
      </div>
    </PageContainer>
  );
};
