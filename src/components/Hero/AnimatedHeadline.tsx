import React from 'react';
import { motion } from 'motion/react';

interface AnimatedHeadlineProps {
  title: string;
  subtitle: React.ReactNode;
}

export const AnimatedHeadline: React.FC<AnimatedHeadlineProps> = ({ title, subtitle }) => {
  return (
    <div className="flex flex-col gap-4">
      <motion.h1 
        initial={{ opacity: 0, y: 40 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.8, ease: "easeOut" }}
        className="text-5xl md:text-7xl lg:text-8xl font-black tracking-tighter text-white max-w-5xl leading-[1.1]"
      >
        {title}
      </motion.h1>
      <motion.div 
        initial={{ opacity: 0, y: 30 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.8, delay: 0.2, ease: "easeOut" }}
      >
        {subtitle}
      </motion.div>
    </div>
  );
};
