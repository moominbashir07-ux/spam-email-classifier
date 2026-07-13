import logging
from typing import Dict, Any

logger = logging.getLogger(__name__)

class TelemetryService:
    def __init__(self):
        self._prediction_count = 0
        self._total_latency = 0.0
        self._error_count = 0
        self._cache_hits = 0
        self._cache_misses = 0

    def record_prediction(self, latency_ms: float):
        self._prediction_count += 1
        self._total_latency += latency_ms

    def record_error(self):
        self._error_count += 1

    def record_cache_hit(self):
        self._cache_hits += 1

    def record_cache_miss(self):
        self._cache_misses += 1

    def get_metrics(self) -> Dict[str, Any]:
        total_cache_requests = self._cache_hits + self._cache_misses
        cache_hit_ratio = self._cache_hits / total_cache_requests if total_cache_requests > 0 else 0.0
        avg_latency = self._total_latency / self._prediction_count if self._prediction_count > 0 else 0.0

        return {
            "prediction_count": self._prediction_count,
            "average_latency_ms": avg_latency,
            "error_count": self._error_count,
            "cache_hit_ratio": cache_hit_ratio
        }

telemetry_service = TelemetryService()
