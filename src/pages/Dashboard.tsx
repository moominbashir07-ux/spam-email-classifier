import React from 'react';
import { PageContainer } from '../components/Layout/PageContainer';
import { SectionTitle } from '../components/Common/SectionTitle';
import { EmailAnalyzer } from '../components/Prediction/EmailAnalyzer';
import { StatsCards } from '../components/Dashboard/StatsCards';
import { AnalyticsChart } from '../components/Dashboard/AnalyticsChart';
import { PredictionTimeline } from '../components/Integration/PredictionTimeline';

export const Dashboard = () => {
  return (
    <PageContainer>
      <div className="max-w-7xl mx-auto px-6 py-12 flex flex-col gap-12">
        <SectionTitle 
          title="Intelligence Dashboard" 
          subtitle="Real-time monitoring and email payload analysis powered by advanced NLP models."
        />
        
        <EmailAnalyzer />
        
        <div className="border-t border-white/5 pt-12 mt-4">
          <SectionTitle 
            title="System Telemetry" 
            className="mb-8"
          />
          <div className="flex flex-col gap-8">
            <StatsCards />
            <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
              <AnalyticsChart />
              <PredictionTimeline />
            </div>
          </div>
        </div>
      </div>
    </PageContainer>
  );
};
