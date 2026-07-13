# SpamShield AI - Frontend

Premium SaaS-quality React frontend for the SpamShield AI prediction engine.

## Architecture

- **Framework**: React 18 with Vite
- **Styling**: Tailwind CSS v4 with custom `index.css` animations
- **Motion**: Framer Motion (`motion/react`) for fluid, GPU-accelerated animations
- **State/Data Fetching**: `@tanstack/react-query` & `axios`
- **Routing**: `react-router-dom`
- **Icons**: `lucide-react`
- **Charts**: `recharts`

## Folder Structure

```
src/
├── components/
│   ├── Common/        # Reusable UI components (GlassCard, AnimatedButton, etc)
│   ├── Dashboard/     # Dashboard specific views (StatsCards, AnalyticsChart, etc)
│   ├── Hero/          # Landing page hero components (CursorSpotlight, HeroSection)
│   ├── Layout/        # Shell components (Navbar, Footer, PageContainer)
│   └── Prediction/    # Core prediction interfaces (EmailAnalyzer)
├── hooks/             # Custom React hooks (usePrediction, useSpotlight)
├── pages/             # Route components
├── services/          # API integration layer (Axios instance)
├── styles/            # Optional stylesheet overrides (merged into index.css)
├── types/             # TypeScript interfaces for API payloads
└── utils.ts           # Shared utilities (Tailwind classes merger)
```

## Setup Instructions

1. Ensure the FastAPI backend is running on `localhost:8000`.
2. Install frontend dependencies (if not already done via tool):
   ```bash
   npm install
   ```
3. Run the development server:
   ```bash
   npm run dev
   ```

## Key Features

- **Cursor Spotlight**: Highly performant custom radial gradient mask following the mouse, revealing a glowing AI cyber-mesh layer.
- **Glassmorphism**: Elegant blur effects and borders defining the dark-mode aesthetic.
- **API Integration**: React Query mutations and queries linked directly to the Phase 8 FastAPI endpoints.
