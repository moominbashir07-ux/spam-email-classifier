import hashlib
from collections import OrderedDict
from threading import Lock

class PredictionCache:
    """Thread-safe LRU Cache for text predictions."""
    
    def __init__(self, capacity: int = 1000):
        self.capacity = capacity
        self.cache = OrderedDict()
        self.lock = Lock()
        
    def _hash(self, text: str) -> str:
        """Creates a stable hash for the text input."""
        return hashlib.md5(text.encode('utf-8', errors='ignore')).hexdigest()
        
    def get(self, text: str):
        """Retrieves a cached prediction if it exists."""
        key = self._hash(text)
        with self.lock:
            if key in self.cache:
                self.cache.move_to_end(key)
                return self.cache[key]
        return None
        
    def set(self, text: str, result: dict):
        """Stores a prediction in the cache."""
        key = self._hash(text)
        with self.lock:
            if key in self.cache:
                self.cache.move_to_end(key)
            self.cache[key] = result
            if len(self.cache) > self.capacity:
                self.cache.popitem(last=False)
