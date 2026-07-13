import hashlib
from collections import OrderedDict
from threading import Lock

class CacheService:
    """Thread-safe LRU Cache for predictions."""
    
    def __init__(self, capacity: int = 5000):
        self.capacity = capacity
        self.cache = OrderedDict()
        self.lock = Lock()
        self.hits = 0
        self.misses = 0
        
    def _hash(self, text: str) -> str:
        return hashlib.md5(text.encode('utf-8')).hexdigest()
        
    def get(self, text: str):
        key = self._hash(text)
        with self.lock:
            if key in self.cache:
                self.cache.move_to_end(key)
                self.hits += 1
                return self.cache[key]
            self.misses += 1
        return None
        
    def set(self, text: str, result: dict):
        key = self._hash(text)
        with self.lock:
            if key in self.cache:
                self.cache.move_to_end(key)
            self.cache[key] = result
            if len(self.cache) > self.capacity:
                self.cache.popitem(last=False)
                
    def get_hit_ratio(self) -> float:
        total = self.hits + self.misses
        if total == 0:
            return 0.0
        return self.hits / total

cache_service = CacheService()
