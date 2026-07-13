import React from 'react';
import { usePredictionContext } from '../../contexts/PredictionContext';
import { ShieldAlert, ShieldCheck, Download, Trash2, Search } from 'lucide-react';
import { GlassCard } from '../Common/GlassCard';
import { AnimatedButton } from '../Common/AnimatedButton';
import { useToast } from '../Notifications/ToastProvider';

export const PredictionTimeline = () => {
  const { history, clearHistory } = usePredictionContext();
  const [searchTerm, setSearchTerm] = React.useState('');
  const { addToast } = useToast();

  const filteredHistory = history.filter(h => 
    h.prediction_label.toLowerCase().includes(searchTerm.toLowerCase()) ||
    h.latency_ms.toString().includes(searchTerm)
  );

  const handleExport = () => {
    const blob = new Blob([JSON.stringify(history, null, 2)], { type: 'application/json' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `spamshield-history-${new Date().toISOString()}.json`;
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    URL.revokeObjectURL(url);
    addToast('History exported successfully', 'success');
  };

  const handleClear = () => {
    clearHistory();
    addToast('History cleared', 'info');
  };

  return (
    <GlassCard className="p-6 overflow-hidden flex flex-col h-full">
      <div className="flex flex-col sm:flex-row justify-between items-start sm:items-center gap-4 mb-6">
        <h3 className="text-xl font-bold text-white">Prediction Timeline</h3>
        
        <div className="flex items-center gap-2 w-full sm:w-auto">
          <div className="relative flex-grow sm:flex-grow-0">
            <Search className="absolute left-3 top-1/2 -translate-y-1/2 w-4 h-4 text-zinc-500" />
            <input 
              type="text" 
              placeholder="Search history..." 
              value={searchTerm}
              onChange={(e) => setSearchTerm(e.target.value)}
              className="w-full sm:w-48 bg-black/40 border border-white/10 rounded-full pl-9 pr-4 py-1.5 text-sm text-white focus:outline-none focus:border-[#2563eb] transition-colors"
            />
          </div>
          <button onClick={handleExport} className="p-2 bg-white/5 border border-white/10 rounded-lg text-zinc-400 hover:text-white hover:bg-white/10 transition-colors" title="Export History">
            <Download className="w-4 h-4" />
          </button>
          <button onClick={handleClear} className="p-2 bg-white/5 border border-white/10 rounded-lg text-red-400 hover:text-red-300 hover:bg-red-500/10 transition-colors" title="Clear History">
            <Trash2 className="w-4 h-4" />
          </button>
        </div>
      </div>
      
      <div className="overflow-x-auto overflow-y-auto max-h-[400px]">
        {filteredHistory.length === 0 ? (
          <div className="text-center text-zinc-500 py-8">
            No prediction history available.
          </div>
        ) : (
          <table className="w-full text-left text-sm text-zinc-400">
            <thead className="text-xs uppercase bg-white/5 text-zinc-300 sticky top-0 backdrop-blur-md">
              <tr>
                <th className="px-4 py-3 rounded-tl-lg">Status</th>
                <th className="px-4 py-3">Confidence</th>
                <th className="px-4 py-3">Latency</th>
                <th className="px-4 py-3 rounded-tr-lg text-right">Time</th>
              </tr>
            </thead>
            <tbody>
              {filteredHistory.map((item, i) => (
                <tr key={`${item.timestamp}-${i}`} className="border-b border-white/5 last:border-0 hover:bg-white/5 transition-colors">
                  <td className="px-4 py-4">
                    <div className="flex items-center gap-2">
                      {item.prediction_label === 'Spam' ? (
                        <ShieldAlert className="w-4 h-4 text-red-400" />
                      ) : (
                        <ShieldCheck className="w-4 h-4 text-emerald-400" />
                      )}
                      <span className={item.prediction_label === 'Spam' ? 'text-red-400 font-medium' : 'text-emerald-400 font-medium'}>
                        {item.prediction_label}
                      </span>
                    </div>
                  </td>
                  <td className="px-4 py-4">
                    <div className="flex items-center gap-2">
                      <div className="w-16 h-1.5 bg-white/10 rounded-full overflow-hidden">
                        <div 
                          className={`h-full ${item.prediction_label === 'Spam' ? 'bg-red-400' : 'bg-emerald-400'}`} 
                          style={{ width: `${item.confidence_score * 100}%` }}
                        />
                      </div>
                      <span className="font-mono">{(item.confidence_score * 100).toFixed(1)}%</span>
                    </div>
                  </td>
                  <td className="px-4 py-4 font-mono">{item.latency_ms.toFixed(1)}ms</td>
                  <td className="px-4 py-4 text-right">{new Date(item.timestamp).toLocaleTimeString()}</td>
                </tr>
              ))}
            </tbody>
          </table>
        )}
      </div>
    </GlassCard>
  );
};
