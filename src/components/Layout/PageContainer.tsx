import React from 'react';
import { Navbar } from './Navbar';
import { Footer } from './Footer';
import { cn } from '../../utils';

interface PageContainerProps {
  children: React.ReactNode;
  className?: string;
  withSpotlight?: boolean;
}

export const PageContainer: React.FC<PageContainerProps> = ({ children, className, withSpotlight = false }) => {
  return (
    <div className="min-h-screen bg-zinc-950 text-zinc-50 flex flex-col font-sans selection:bg-[#ff7a2f]/30">
      <Navbar />
      <main className={cn("flex-grow pt-20", className, withSpotlight ? "" : "relative z-10")}>
        {children}
      </main>
      {!withSpotlight && <Footer />}
    </div>
  );
};
