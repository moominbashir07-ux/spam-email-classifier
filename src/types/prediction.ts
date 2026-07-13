export interface PredictionResponse {
  prediction_label: string;
  confidence_score: number;
  spam_probability: number;
  entropy_score: number;
  latency_ms: number;
  timestamp: string;
}

export interface BatchPredictionResponse {
  results: PredictionResponse[];
  total_latency_ms: number;
  batch_size: number;
}

export interface HealthResponse {
  status: string;
  model_loaded: boolean;
  vectorizer_loaded: boolean;
  memory_usage_mb: number;
  uptime_seconds: number;
  version: string;
}

export interface MetricsResponse {
  prediction_count: number;
  average_latency_ms: number;
  cache_hit_ratio: number;
  memory_usage_mb: number;
  model_version: string;
}
