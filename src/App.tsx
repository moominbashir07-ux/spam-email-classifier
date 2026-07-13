import React, { Suspense } from 'react';
import { Routes, Route } from 'react-router-dom';
import { OfflineBanner } from './components/Notifications/OfflineBanner';

// Lazy loaded routes for bundle splitting
const Home = React.lazy(() => import('./pages/Home').then(module => ({ default: module.Home })));
const Dashboard = React.lazy(() => import('./pages/Dashboard').then(module => ({ default: module.Dashboard })));
const About = React.lazy(() => import('./pages/About').then(module => ({ default: module.About })));
const Settings = React.lazy(() => import('./pages/Settings').then(module => ({ default: module.Settings })));

// Loading fallback
const PageLoader = () => (
  <div className="min-h-screen flex items-center justify-center bg-zinc-950">
    <div className="w-8 h-8 border-4 border-[#2563eb] border-t-transparent rounded-full animate-spin"></div>
  </div>
);

function App() {
  return (
    <>
      <OfflineBanner />
      <Suspense fallback={<PageLoader />}>
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/dashboard" element={<Dashboard />} />
          <Route path="/about" element={<About />} />
          <Route path="/settings" element={<Settings />} />
        </Routes>
      </Suspense>
    </>
  );
}

export default App;
