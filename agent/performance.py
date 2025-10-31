"""Performance monitoring and optimization utilities."""
import time
from typing import Callable, Any
from functools import wraps


def profile_execution(func: Callable) -> Callable:
    """Decorator to profile function execution time."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        elapsed = time.time() - start
        print(f"[PROFILE] {func.__name__} took {elapsed:.2f}s")
        return result
    return wrapper


class PerformanceMetrics:
    """Track performance metrics for investigations."""
    
    def __init__(self):
        self.metrics = {}
    
    def record(self, key: str, value: float) -> None:
        """Record a metric value."""
        if key not in self.metrics:
            self.metrics[key] = []
        self.metrics[key].append(value)
    
    def average(self, key: str) -> float:
        """Get average for a metric."""
        if key not in self.metrics or not self.metrics[key]:
            return 0.0
        return sum(self.metrics[key]) / len(self.metrics[key])
    
    def summary(self) -> dict:
        """Get summary of all metrics."""
        return {k: self.average(k) for k in self.metrics}
