import React from 'react';

export const BackgroundReveal = () => {
  return (
    <div className="absolute inset-0 pointer-events-none opacity-20">
      <div className="absolute top-1/4 left-1/4 w-[40vw] h-[40vw] bg-[#ff7a2f] rounded-full blur-[150px] mix-blend-screen" />
      <div className="absolute bottom-1/4 right-1/4 w-[50vw] h-[50vw] bg-[#2563eb] rounded-full blur-[150px] mix-blend-screen" />
    </div>
  );
};
