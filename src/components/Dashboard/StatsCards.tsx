import React from 'react';
import { motion } from 'motion/react';
import { GlassCard } from '../Common/GlassCard';
import { useMetrics, useHealth } from '../../hooks/usePrediction';
import { Activity, Cpu, HardDrive, Database, Zap } from 'lucide-react';

export const StatsCards = () => {
  const { data: metrics } = useMetrics();
  const { data: health } = useHealth();

  const stats = [
    {
      title: "Total Predictions",
      value: metrics?.prediction_count.toLocaleString() ?? "-",
      icon: Database,
      color: "text-[#2563eb]"
    },
    {
      title: "Cache Hit Ratio",
      value: metrics ? `${(metrics.cache_hit_ratio * 100).toFixed(1)}%` : "-",
      icon: Zap,
      color: "text-[#ff7a2f]"
    },
    {
      title: "System Status",
      value: health?.status === "healthy" ? "Online" : "Degraded",
      icon: Activity,
      color: health?.status === "healthy" ? "text-emerald-400" : "text-red-400"
    },
    {
      title: "Memory Usage",
      value: health ? `${health.memory_usage_mb.toFixed(1)} MB` : "-",
      icon: HardDrive,
      color: "text-purple-400"
    },
    {
      title: "Model Version",
      value: metrics?.model_version ?? "-",
      icon: Cpu,
      color: "text-zinc-400"
    }
  ];

  return (
    <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
      {stats.map((stat, i) => {
        const Icon = stat.icon;
        return (
          <motion.div
            key={stat.title}
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: i * 0.1 }}
          >
            <GlassCard className="p-6 flex items-center justify-between">
              <div>
                <p className="text-zinc-500 text-sm font-medium mb-1">{stat.title}</p>
                <h4 className="text-2xl font-black text-white tracking-tight">{stat.value}</h4>
              </div>
              <div className={`p-4 rounded-xl bg-white/5 ${stat.color}`}>
                <Icon className="w-6 h-6" />
              </div>
            </GlassCard>
          </motion.div>
        );
      })}
    </div>
  );
};
