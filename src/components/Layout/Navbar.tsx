import React from 'react';
import { Shield, Activity, FileText, Settings } from 'lucide-react';
import { Link, useLocation } from 'react-router-dom';
import { cn } from '../../utils';
import { AnimatedButton } from '../Common/AnimatedButton';
import { ConnectionStatus } from '../Integration/ConnectionStatus';
import { ApiLatencyBadge } from '../Integration/ApiLatencyBadge';

export const Navbar = () => {
  const location = useLocation();
  
  const navItems = [
    { name: 'Home', path: '/', icon: Shield },
    { name: 'Dashboard', path: '/dashboard', icon: Activity },
    { name: 'About', path: '/about', icon: FileText },
    { name: 'Settings', path: '/settings', icon: Settings },
  ];

  return (
    <header className="fixed top-0 inset-x-0 z-50 border-b border-white/5 bg-black/50 backdrop-blur-md">
      <div className="max-w-7xl mx-auto px-6 h-20 flex items-center justify-between">
        <div className="flex items-center gap-6">
          <Link to="/" className="flex items-center gap-3 group">
            <div className="w-10 h-10 rounded-xl bg-gradient-to-br from-[#ff7a2f] to-[#2563eb] flex items-center justify-center p-[2px]">
              <div className="w-full h-full bg-black rounded-[10px] flex items-center justify-center group-hover:bg-transparent transition-colors duration-300">
                <Shield className="w-5 h-5 text-white" />
              </div>
            </div>
            <span className="font-bold text-xl tracking-tight text-white hidden sm:block">SpamShield <span className="text-[#ff7a2f]">AI</span></span>
          </Link>
          <div className="hidden lg:flex items-center gap-3">
            <ConnectionStatus />
            <ApiLatencyBadge />
          </div>
        </div>

        <nav className="hidden md:flex items-center gap-8">
          {navItems.map((item) => {
            const isActive = location.pathname === item.path;
            const Icon = item.icon;
            return (
              <Link
                key={item.name}
                to={item.path}
                className={cn(
                  "flex items-center gap-2 text-sm font-medium transition-colors hover:text-white",
                  isActive ? "text-white" : "text-zinc-400"
                )}
              >
                <Icon className="w-4 h-4" />
                {item.name}
              </Link>
            );
          })}
        </nav>

        <div className="flex items-center gap-4">
          <Link to="/dashboard">
            <AnimatedButton size="sm" variant="primary">
              Analyze Email
            </AnimatedButton>
          </Link>
        </div>
      </div>
    </header>
  );
};
