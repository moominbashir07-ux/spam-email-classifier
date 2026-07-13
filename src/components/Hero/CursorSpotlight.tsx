import React, { useEffect, useRef } from 'react';
import { useSpotlight } from '../../hooks/useSpotlight';

interface CursorSpotlightProps {
  children?: React.ReactNode;
}

export const CursorSpotlight: React.FC<CursorSpotlightProps> = ({ children }) => {
  const { position } = useSpotlight();
  const spotlightRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    if (spotlightRef.current) {
      // Update mask position using custom properties for performance
      spotlightRef.current.style.setProperty('--mouse-x', `${position.x}px`);
      spotlightRef.current.style.setProperty('--mouse-y', `${position.y}px`);
    }
  }, [position]);

  return (
    <>
      <div className="fixed inset-0 z-0 overflow-hidden pointer-events-none">
        {/* Base Dark Background */}
        <div className="absolute inset-0 bg-zinc-950" />
        
        {/* Base Pattern */}
        <div className="absolute inset-0 opacity-[0.03] bg-[url('data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iNjAiIGhlaWdodD0iNjAiIHZpZXdCb3g9IjAgMCA2MCA2MCIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj48ZyBmaWxsPSJub25lIiBmaWxsLXJ1bGU9ImV2ZW5vZGQiPjxwYXRoIGQ9Ik0zNiAzNHYtNGgtMnY0aC00djJoNHY0aDJ2LTRoNHYtMmgtNHptMC0zMFYwaC0ydjRoLTR2Mmg0djRoMnYtNGg0VjRoLTR6bS0zMCAwVjBoLTJ2NGgtNHYyaDR2NGgydi00aDRWNGgtNHpNMzYgNjR2LTRoLTJ2NGgtNHYyaDR2NGgydi00aDR2LTJoLTR6bS0xOC0xMnYtNGgtMnY0aC00djJoNHY0aDJ2LTRoNHYtMmgtNHptLTE4IDB2LTRoLTIxdjRoLTR2Mmg0djRoMnYtNGg0di0yaC00eiIgZmlsbD0iI2ZmZmZmZiIgZmlsbC1vcGFjaXR5PSIwLjEiLz48L2c+PC9zdmc+')] mix-blend-overlay" />

        {/* Spotlight Reveal Layer */}
        <div 
          ref={spotlightRef}
          className="absolute inset-0 spotlight-mask"
        >
          {/* Colorful AI/Cyber Background that gets revealed */}
          <div className="absolute inset-0 bg-gradient-to-br from-zinc-900 via-black to-[#050510]">
             {/* Abstract glowing orbs */}
            <div className="absolute top-[20%] left-[20%] w-96 h-96 bg-[#ff7a2f]/20 rounded-full blur-[100px] animate-pulse-slow" />
            <div className="absolute top-[60%] right-[20%] w-[500px] h-[500px] bg-[#2563eb]/20 rounded-full blur-[120px] animate-pulse-slow delay-1000" />
            
            {/* Cyber mesh / grid */}
            <div className="absolute inset-0 bg-[linear-gradient(rgba(255,255,255,0.02)_1px,transparent_1px),linear-gradient(90deg,rgba(255,255,255,0.02)_1px,transparent_1px)] bg-[size:40px_40px] [mask-image:radial-gradient(ellipse_80%_80%_at_50%_50%,#000_70%,transparent_100%)]" />
          </div>
        </div>
      </div>
      <div className="relative z-10 w-full min-h-screen">
        {children}
      </div>
    </>
  );
};
