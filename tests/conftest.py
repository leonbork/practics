"""
Pytest configuration and shared fixtures for interview practice tests.

This file provides:
- Shared fixtures for all tests
- Test setup and teardown
- Custom pytest hooks
- Reusable test data
"""

import pytest
import sys
import os
from typing import List, Generator

# Add project root to path for imports
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from data_structures import ListNode, TreeNode, create_linked_list, create_binary_tree


# ============================================================================
# Session-level fixtures (run once per test session)
# ============================================================================

@pytest.fixture(scope="session", autouse=True)
def test_session_setup():
    """Setup before all tests, cleanup after all tests."""
    print("\n🚀 Starting test session...")
    yield
    print("\n✅ Test session complete!")


# ============================================================================
# Function-level fixtures (run for each test)
# ============================================================================

@pytest.fixture
def sample_array() -> List[int]:
    """Provide a sample array for testing."""
    return [1, 2, 3, 4, 5]


@pytest.fixture
def empty_array() -> List[int]:
    """Provide an empty array for testing."""
    return []


@pytest.fixture
def sample_linked_list() -> ListNode:
    """Provide a sample linked list for testing."""
    return create_linked_list([1, 2, 3, 4, 5])


@pytest.fixture
def empty_linked_list() -> None:
    """Provide an empty linked list for testing."""
    return None


@pytest.fixture
def sample_binary_tree() -> TreeNode:
    """Provide a sample binary tree for testing."""
    return create_binary_tree([1, 2, 3, 4, 5, 6, 7])


@pytest.fixture
def empty_tree() -> None:
    """Provide an empty tree for testing."""
    return None


@pytest.fixture
def sample_string() -> str:
    """Provide a sample string for testing."""
    return "hello world"


@pytest.fixture
def empty_string() -> str:
    """Provide an empty string for testing."""
    return ""


# ============================================================================
# Cleanup fixtures
# ============================================================================

@pytest.fixture
def cleanup_temp_data():
    """
    Fixture that provides cleanup after test.
    
    Usage:
        def test_something(cleanup_temp_data):
            temp_data = cleanup_temp_data
            temp_data.append("some data")
            # Data will be cleaned up automatically after test
    """
    temp_data = []
    yield temp_data
    # Cleanup happens here
    temp_data.clear()


@pytest.fixture(autouse=True)
def reset_state():
    """
    Auto-run fixture that ensures clean state for each test.
    Runs before and after every test automatically.
    """
    # Setup: runs before each test
    yield
    # Teardown: runs after each test
    # Add any global state cleanup here if needed
    pass


# ============================================================================
# Parametrize helpers
# ============================================================================

def array_test_cases():
    """Common array test cases for parametrized tests."""
    return [
        ([1, 2, 3], 3),
        ([1], 1),
        ([], 0),
        ([1, 2, 3, 4, 5], 5),
    ]


def string_test_cases():
    """Common string test cases for parametrized tests."""
    return [
        ("hello", 5),
        ("", 0),
        ("a", 1),
        ("hello world", 11),
    ]


# ============================================================================
# Custom pytest hooks
# ============================================================================

def pytest_collection_modifyitems(config, items):
    """
    Modify test collection to add custom behavior.
    
    This hook runs after test collection and can:
    - Add markers dynamically
    - Skip tests based on conditions
    - Reorder tests
    """
    # Example: Add 'slow' marker to tests that take > 1 second
    # for item in items:
    #     if "slow" in item.nodeid:
    #         item.add_marker(pytest.mark.slow)
    pass


def pytest_configure(config):
    """
    Configure pytest with custom settings.
    Called once at the start of a test run.
    """
    # Register custom markers (already in pytest.ini, but can add more here)
    config.addinivalue_line(
        "markers", "integration: mark test as integration test"
    )
    config.addinivalue_line(
        "markers", "slow: mark test as slow running"
    )


def pytest_runtest_setup(item):
    """
    Called before each test runs.
    Can be used for per-test setup.
    """
    pass


def pytest_runtest_teardown(item, nextitem):
    """
    Called after each test runs.
    Can be used for per-test cleanup.
    """
    pass


# ============================================================================
# Assertion helpers
# ============================================================================

def assert_linked_lists_equal(l1: ListNode, l2: ListNode) -> None:
    """
    Assert that two linked lists are equal.
    
    Args:
        l1: First linked list
        l2: Second linked list
        
    Raises:
        AssertionError: If lists are not equal
    """
    from data_structures import linked_list_to_list
    list1 = linked_list_to_list(l1)
    list2 = linked_list_to_list(l2)
    assert list1 == list2, f"Lists not equal: {list1} != {list2}"


def assert_trees_equal(t1: TreeNode, t2: TreeNode) -> None:
    """
    Assert that two binary trees are equal.
    
    Args:
        t1: First tree
        t2: Second tree
        
    Raises:
        AssertionError: If trees are not equal
    """
    from data_structures import tree_to_list
    tree1 = tree_to_list(t1)
    tree2 = tree_to_list(t2)
    assert tree1 == tree2, f"Trees not equal: {tree1} != {tree2}"


# ============================================================================
# Performance testing helpers
# ============================================================================

@pytest.fixture
def benchmark_timer():
    """
    Simple timer for benchmarking test performance.
    
    Usage:
        def test_performance(benchmark_timer):
            with benchmark_timer("my operation"):
                # code to benchmark
                pass
    """
    import time
    from contextlib import contextmanager
    
    @contextmanager
    def timer(name: str):
        start = time.time()
        yield
        elapsed = time.time() - start
        print(f"\n⏱️  {name}: {elapsed:.4f}s")
    
    return timer
