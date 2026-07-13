# Performance Checklist

## Backend
- [x] TF-IDF Vectorizer pre-loaded and cached in memory.
- [x] LinearSVC pre-loaded.
- [x] Uvicorn workers scaled based on available CPU cores (`--workers 4`).
- [x] Zero disk I/O on critical path (predictions).

## Frontend
- [x] Route-based code splitting (React.lazy + Suspense) implemented for `/`, `/dashboard`, `/about`, `/settings`.
- [x] Static assets minified and compressed in production via Vite.
- [x] Nginx caches static assets for 6 months (`Cache-Control`).
- [x] React Query caches API responses and deduplicates simultaneous requests.

## Network
- [x] HTTP/2 enabled (if TLS termination is configured upstream).
- [x] GZIP/Brotli compression ready (configurable in Nginx).
