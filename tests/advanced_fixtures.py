"""
Advanced pytest fixtures and utilities for professional testing.

Extends conftest.py with:
- Parameterized test data
- Performance benchmarking
- Test isolation
- Advanced mocking
"""

import pytest
import functools
from typing import List, Callable, Any
from contextlib import contextmanager


# ============================================================================
# Parameterized Test Data
# ============================================================================

class TestDataProvider:
    """Centralized test data provider for parameterized tests."""
    
    @staticmethod
    def array_test_cases():
        """Common array test cases."""
        return [
            pytest.param([1, 2, 3], id="small_array"),
            pytest.param([1], id="single_element"),
            pytest.param([], id="empty_array"),
            pytest.param(list(range(100)), id="large_array"),
            pytest.param([-1, 0, 1], id="with_negatives"),
        ]
    
    @staticmethod
    def string_test_cases():
        """Common string test cases."""
        return [
            pytest.param("hello", id="simple"),
            pytest.param("", id="empty"),
            pytest.param("a", id="single_char"),
            pytest.param("Hello World!", id="with_spaces_caps"),
            pytest.param("12345", id="numeric_string"),
        ]
    
    @staticmethod
    def edge_cases():
        """Common edge cases."""
        return [
            pytest.param(None, id="none"),
            pytest.param([], id="empty"),
            pytest.param([0], id="zero"),
            pytest.param([-1], id="negative"),
        ]


# ============================================================================
# Performance Testing
# ============================================================================

@pytest.fixture
def performance_tracker():
    """
    Track performance metrics across tests.
    
    Usage:
        def test_perf(performance_tracker):
            with performance_tracker.measure("operation"):
                expensive_function()
            
            assert performance_tracker.get_time("operation") < 1.0
    """
    import time
    
    class PerformanceTracker:
        def __init__(self):
            self.metrics = {}
        
        @contextmanager
        def measure(self, name: str):
            start = time.perf_counter()
            yield
            elapsed = time.perf_counter() - start
            self.metrics[name] = elapsed
        
        def get_time(self, name: str) -> float:
            return self.metrics.get(name, 0.0)
        
        def assert_faster_than(self, name: str, max_time: float):
            actual = self.get_time(name)
            assert actual < max_time, f"{name} took {actual:.4f}s, expected < {max_time}s"
    
    return PerformanceTracker()


# ============================================================================
# Test Isolation
# ============================================================================

@pytest.fixture
def isolated_test(monkeypatch):
    """
    Ensure test isolation by preventing side effects.
    
    Usage:
        def test_isolated(isolated_test):
            # Test runs in isolation
            pass
    """
    # Save original state
    import sys
    original_modules = sys.modules.copy()
    
    yield
    
    # Restore state
    sys.modules.clear()
    sys.modules.update(original_modules)


# ============================================================================
# Retry Mechanism
# ============================================================================

def retry_on_failure(max_attempts: int = 3, delay: float = 0.1):
    """
    Decorator to retry flaky tests.
    
    Usage:
        @retry_on_failure(max_attempts=3)
        def test_flaky():
            assert random.random() > 0.5
    """
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            import time
            last_exception = None
            
            for attempt in range(max_attempts):
                try:
                    return func(*args, **kwargs)
                except AssertionError as e:
                    last_exception = e
                    if attempt < max_attempts - 1:
                        time.sleep(delay)
                        continue
                    raise
            
            raise last_exception
        
        return wrapper
    return decorator


# ============================================================================
# Snapshot Testing
# ============================================================================

@pytest.fixture
def snapshot(request):
    """
    Simple snapshot testing for output verification.
    
    Usage:
        def test_output(snapshot):
            result = complex_function()
            snapshot.assert_match(result, "expected_output")
    """
    import json
    import os
    
    class SnapshotTester:
        def __init__(self, test_name):
            self.test_name = test_name
            self.snapshot_dir = os.path.join("tests", "snapshots")
            os.makedirs(self.snapshot_dir, exist_ok=True)
        
        def assert_match(self, actual, name: str):
            snapshot_file = os.path.join(
                self.snapshot_dir,
                f"{self.test_name}_{name}.json"
            )
            
            actual_json = json.dumps(actual, indent=2, sort_keys=True)
            
            if os.path.exists(snapshot_file):
                with open(snapshot_file, 'r') as f:
                    expected_json = f.read()
                assert actual_json == expected_json, \
                    f"Snapshot mismatch for {name}"
            else:
                # Create snapshot
                with open(snapshot_file, 'w') as f:
                    f.write(actual_json)
    
    return SnapshotTester(request.node.name)


# ============================================================================
# Memory Profiling
# ============================================================================

@pytest.fixture
def memory_profiler():
    """
    Profile memory usage during tests.
    
    Usage:
        def test_memory(memory_profiler):
            with memory_profiler.track():
                large_data = [0] * 1000000
            
            assert memory_profiler.peak_mb < 100
    """
    import tracemalloc
    
    class MemoryProfiler:
        def __init__(self):
            self.peak_mb = 0
        
        @contextmanager
        def track(self):
            tracemalloc.start()
            yield
            current, peak = tracemalloc.get_traced_memory()
            self.peak_mb = peak / 1024 / 1024
            tracemalloc.stop()
    
    return MemoryProfiler()


# ============================================================================
# Test Utilities
# ============================================================================

def parametrize_with_cases(test_cases: List[Any]):
    """
    Helper to parametrize tests with named cases.
    
    Usage:
        @parametrize_with_cases([
            ("case1", [1, 2], 3),
            ("case2", [2, 3], 5),
        ])
        def test_sum(name, arr, expected):
            assert sum(arr) == expected
    """
    ids = [case[0] for case in test_cases]
    values = [case[1:] for case in test_cases]
    
    return pytest.mark.parametrize(
        ",".join([f"arg{i}" for i in range(len(values[0]))]),
        values,
        ids=ids
    )


# ============================================================================
# Custom Assertions
# ============================================================================

def assert_performance(func: Callable, max_time: float, *args, **kwargs):
    """Assert function completes within time limit."""
    import time
    start = time.perf_counter()
    result = func(*args, **kwargs)
    elapsed = time.perf_counter() - start
    assert elapsed < max_time, f"Took {elapsed:.4f}s, expected < {max_time}s"
    return result


def assert_memory_usage(func: Callable, max_mb: float, *args, **kwargs):
    """Assert function uses less than max memory."""
    import tracemalloc
    tracemalloc.start()
    result = func(*args, **kwargs)
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    peak_mb = peak / 1024 / 1024
    assert peak_mb < max_mb, f"Used {peak_mb:.2f}MB, expected < {max_mb}MB"
    return result
