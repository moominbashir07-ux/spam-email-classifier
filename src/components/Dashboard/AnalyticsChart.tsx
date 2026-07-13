import React from 'react';
import { GlassCard } from '../Common/GlassCard';
import {
  AreaChart,
  Area,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  ResponsiveContainer
} from 'recharts';

const mockData = Array.from({ length: 24 }).map((_, i) => ({
  time: `${i}:00`,
  predictions: Math.floor(Math.random() * 500) + 100,
  latency: Math.random() * 15 + 5,
}));

export const AnalyticsChart = () => {
  return (
    <GlassCard className="p-6 h-[400px] flex flex-col">
      <h3 className="text-xl font-bold text-white mb-6">Prediction Volume & Latency</h3>
      <div className="flex-grow w-full">
        <ResponsiveContainer width="100%" height="100%">
          <AreaChart data={mockData} margin={{ top: 10, right: 10, left: -20, bottom: 0 }}>
            <defs>
              <linearGradient id="colorPredictions" x1="0" y1="0" x2="0" y2="1">
                <stop offset="5%" stopColor="#2563eb" stopOpacity={0.3}/>
                <stop offset="95%" stopColor="#2563eb" stopOpacity={0}/>
              </linearGradient>
              <linearGradient id="colorLatency" x1="0" y1="0" x2="0" y2="1">
                <stop offset="5%" stopColor="#ff7a2f" stopOpacity={0.3}/>
                <stop offset="95%" stopColor="#ff7a2f" stopOpacity={0}/>
              </linearGradient>
            </defs>
            <CartesianGrid strokeDasharray="3 3" stroke="#ffffff10" vertical={false} />
            <XAxis dataKey="time" stroke="#ffffff40" fontSize={12} tickLine={false} axisLine={false} />
            <YAxis yAxisId="left" stroke="#ffffff40" fontSize={12} tickLine={false} axisLine={false} />
            <YAxis yAxisId="right" orientation="right" stroke="#ffffff40" fontSize={12} tickLine={false} axisLine={false} />
            <Tooltip
              contentStyle={{ backgroundColor: '#09090b', borderColor: '#ffffff20', borderRadius: '8px' }}
              itemStyle={{ color: '#fff' }}
            />
            <Area yAxisId="left" type="monotone" dataKey="predictions" stroke="#2563eb" strokeWidth={2} fillOpacity={1} fill="url(#colorPredictions)" />
            <Area yAxisId="right" type="monotone" dataKey="latency" stroke="#ff7a2f" strokeWidth={2} fillOpacity={1} fill="url(#colorLatency)" />
          </AreaChart>
        </ResponsiveContainer>
      </div>
    </GlassCard>
  );
};
