import React from 'react';

export const LoadingAnimation = () => {
  return (
    <div className="flex flex-col items-center justify-center h-64 gap-4">
      <div className="relative w-16 h-16">
        <div className="absolute inset-0 border-4 border-white/10 rounded-full" />
        <div className="absolute inset-0 border-4 border-[#2563eb] rounded-full border-t-transparent animate-spin" />
      </div>
      <p className="text-zinc-400 font-mono text-sm animate-pulse">Processing NLP Pipeline...</p>
    </div>
  );
};
