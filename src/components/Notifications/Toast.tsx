import React from 'react';
import { motion } from 'motion/react';
import { CheckCircle, AlertCircle, AlertTriangle, Info, X } from 'lucide-react';
import { cn } from '../../utils';

interface ToastProps {
  id: string;
  message: string;
  type: 'success' | 'error' | 'warning' | 'info';
  onClose: () => void;
}

const iconMap = {
  success: <CheckCircle className="w-5 h-5 text-emerald-400" />,
  error: <AlertCircle className="w-5 h-5 text-red-400" />,
  warning: <AlertTriangle className="w-5 h-5 text-amber-400" />,
  info: <Info className="w-5 h-5 text-blue-400" />
};

export const Toast: React.FC<ToastProps> = ({ message, type, onClose }) => {
  return (
    <motion.div
      initial={{ opacity: 0, y: 20, scale: 0.95 }}
      animate={{ opacity: 1, y: 0, scale: 1 }}
      exit={{ opacity: 0, scale: 0.95 }}
      className={cn(
        "pointer-events-auto flex items-center gap-3 p-4 rounded-xl border bg-black/80 backdrop-blur-md shadow-2xl min-w-[300px]",
        type === 'success' && "border-emerald-500/20",
        type === 'error' && "border-red-500/20",
        type === 'warning' && "border-amber-500/20",
        type === 'info' && "border-blue-500/20"
      )}
    >
      {iconMap[type]}
      <p className="flex-grow text-sm font-medium text-white">{message}</p>
      <button onClick={onClose} className="text-zinc-500 hover:text-white transition-colors">
        <X className="w-4 h-4" />
      </button>
    </motion.div>
  );
};
