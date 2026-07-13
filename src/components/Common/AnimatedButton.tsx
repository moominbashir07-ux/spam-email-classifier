import React from 'react';
import { motion, HTMLMotionProps } from 'motion/react';
import { cn } from '../../utils';

interface AnimatedButtonProps extends Omit<HTMLMotionProps<"button">, "ref"> {
  variant?: 'primary' | 'secondary' | 'outline';
  size?: 'sm' | 'md' | 'lg';
  children: React.ReactNode;
}

export const AnimatedButton: React.FC<AnimatedButtonProps> = ({
  variant = 'primary',
  size = 'md',
  className,
  children,
  ...props
}) => {
  const baseStyles = "relative inline-flex items-center justify-center font-medium transition-colors focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-offset-black disabled:opacity-50 disabled:pointer-events-none rounded-full overflow-hidden group";
  
  const variants = {
    primary: "bg-[#ff7a2f] text-white hover:bg-[#e06522] focus:ring-[#ff7a2f]",
    secondary: "bg-[#2563eb] text-white hover:bg-[#1d4ed8] focus:ring-[#2563eb]",
    outline: "border border-white/20 bg-transparent text-white hover:bg-white/10 focus:ring-white/50",
  };
  
  const sizes = {
    sm: "px-4 py-2 text-sm",
    md: "px-6 py-3 text-base",
    lg: "px-8 py-4 text-lg",
  };

  return (
    <motion.button
      whileHover={{ scale: 1.02 }}
      whileTap={{ scale: 0.98 }}
      className={cn(baseStyles, variants[variant], sizes[size], className)}
      {...props}
    >
      <span className="relative z-10 flex items-center gap-2">{children}</span>
      {variant !== 'outline' && (
        <div className="absolute inset-0 bg-gradient-to-r from-white/0 via-white/20 to-white/0 -translate-x-[150%] skew-x-[-45deg] group-hover:animate-shine" />
      )}
    </motion.button>
  );
};
