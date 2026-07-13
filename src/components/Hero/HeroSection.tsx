import React from 'react';
import { motion } from 'motion/react';
import { ShieldCheck, ArrowRight } from 'lucide-react';
import { Link } from 'react-router-dom';
import { AnimatedHeadline } from './AnimatedHeadline';
import { CTAButton } from './CTAButton';
import { BackgroundReveal } from './BackgroundReveal';

export const HeroSection = () => {
  return (
    <div className="relative z-10 flex flex-col items-center justify-center min-h-[calc(100vh-5rem)] px-6 text-center">
      <BackgroundReveal />
      <motion.div
        initial={{ opacity: 0, y: 30 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.8, ease: "easeOut" }}
        className="inline-flex items-center gap-2 px-3 py-1.5 rounded-full bg-white/5 border border-white/10 text-zinc-300 text-sm mb-8 backdrop-blur-sm"
      >
        <ShieldCheck className="w-4 h-4 text-[#ff7a2f]" />
        <span>Enterprise-grade machine learning engine</span>
      </motion.div>

      <AnimatedHeadline 
        title="Protect Your Inbox" 
        subtitle={
          <span className="text-transparent bg-clip-text bg-gradient-to-r from-[#ff7a2f] to-[#2563eb] text-5xl md:text-7xl lg:text-8xl font-black tracking-tighter leading-[1.1] block mt-2">
            with AI Intelligence
          </span>
        } 
      />

      <motion.p 
        initial={{ opacity: 0, y: 30 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.8, delay: 0.2, ease: "easeOut" }}
        className="text-lg md:text-xl text-zinc-400 max-w-2xl mt-6 mb-10 leading-relaxed font-light"
      >
        Detects spam emails in milliseconds using advanced NLP and intelligent classification. Secure, fast, and remarkably accurate.
      </motion.p>

      <motion.div 
        initial={{ opacity: 0, y: 30 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.8, delay: 0.3, ease: "easeOut" }}
        className="flex flex-col sm:flex-row items-center gap-4"
      >
        <Link to="/dashboard">
          <CTAButton size="lg" variant="primary" icon={<ArrowRight className="w-5 h-5" />}>
            Analyze Email
          </CTAButton>
        </Link>
        <Link to="/about">
          <CTAButton size="lg" variant="outline">
            View Documentation
          </CTAButton>
        </Link>
      </motion.div>
    </div>
  );
};

