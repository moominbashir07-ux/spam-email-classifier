import React from 'react';
import { Link } from 'react-router-dom';

export const Sidebar = () => {
  return (
    <aside className="w-64 border-r border-white/5 bg-black/20 hidden lg:block">
      <nav className="p-4 flex flex-col gap-2">
        <Link to="/" className="text-zinc-400 hover:text-white py-2 px-4 rounded-md hover:bg-white/5">Home</Link>
        <Link to="/dashboard" className="text-zinc-400 hover:text-white py-2 px-4 rounded-md hover:bg-white/5">Dashboard</Link>
        <Link to="/settings" className="text-zinc-400 hover:text-white py-2 px-4 rounded-md hover:bg-white/5">Settings</Link>
      </nav>
    </aside>
  );
};
