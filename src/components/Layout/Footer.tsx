import React from 'react';
import { Shield } from 'lucide-react';

export const Footer = () => {
  return (
    <footer className="border-t border-white/5 bg-black/50 py-12 mt-20 relative z-10">
      <div className="max-w-7xl mx-auto px-6 flex flex-col md:flex-row justify-between items-center gap-6">
        <div className="flex items-center gap-3">
          <Shield className="w-6 h-6 text-[#ff7a2f]" />
          <span className="font-bold text-lg text-white">SpamShield AI</span>
        </div>
        
        <p className="text-zinc-500 text-sm text-center md:text-left">
          &copy; {new Date().getFullYear()} SpamShield AI. Enterprise-grade intelligent email protection.
        </p>
        
        <div className="flex items-center gap-6 text-sm text-zinc-400">
          <a href="#" className="hover:text-white transition-colors">Privacy</a>
          <a href="#" className="hover:text-white transition-colors">Terms</a>
          <a href="#" className="hover:text-white transition-colors">API</a>
        </div>
      </div>
    </footer>
  );
};
