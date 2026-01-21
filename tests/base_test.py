"""
Base test class with common functionality for all tests.

Provides:
- Common setup/teardown
- Assertion helpers
- Test utilities
- Shared test data
"""

import pytest
from typing import List, Any, Optional
from data_structures import ListNode, TreeNode, linked_list_to_list, tree_to_list


class BaseTest:
    """
    Base class for all test classes.
    
    Provides common functionality:
    - Setup and teardown methods
    - Assertion helpers
    - Test data generators
    - Utility methods
    
    Usage:
        class TestMyProblem(BaseTest):
            def test_something(self):
                # Use inherited methods
                self.assert_equal([1, 2], [1, 2])
    """
    
    @pytest.fixture(autouse=True)
    def setup_method_fixture(self):
        """
        Automatic setup before each test method.
        Runs before every test in classes that inherit from BaseTest.
        """
        self.setup_test()
        yield
        self.teardown_test()
    
    def setup_test(self):
        """
        Override this method to add custom setup logic.
        Called before each test method.
        """
        pass
    
    def teardown_test(self):
        """
        Override this method to add custom teardown logic.
        Called after each test method.
        """
        pass
    
    # ========================================================================
    # Assertion helpers
    # ========================================================================
    
    def assert_equal(self, actual: Any, expected: Any, msg: str = ""):
        """Assert that two values are equal with optional message."""
        assert actual == expected, msg or f"Expected {expected}, got {actual}"
    
    def assert_not_equal(self, actual: Any, expected: Any, msg: str = ""):
        """Assert that two values are not equal."""
        assert actual != expected, msg or f"Expected not {expected}, got {actual}"
    
    def assert_true(self, value: bool, msg: str = ""):
        """Assert that value is True."""
        assert value is True, msg or f"Expected True, got {value}"
    
    def assert_false(self, value: bool, msg: str = ""):
        """Assert that value is False."""
        assert value is False, msg or f"Expected False, got {value}"
    
    def assert_none(self, value: Any, msg: str = ""):
        """Assert that value is None."""
        assert value is None, msg or f"Expected None, got {value}"
    
    def assert_not_none(self, value: Any, msg: str = ""):
        """Assert that value is not None."""
        assert value is not None, msg or "Expected non-None value"
    
    def assert_in(self, item: Any, container: Any, msg: str = ""):
        """Assert that item is in container."""
        assert item in container, msg or f"{item} not in {container}"
    
    def assert_not_in(self, item: Any, container: Any, msg: str = ""):
        """Assert that item is not in container."""
        assert item not in container, msg or f"{item} found in {container}"
    
    def assert_raises(self, exception_type: type, callable_obj, *args, **kwargs):
        """Assert that calling callable raises expected exception."""
        with pytest.raises(exception_type):
            callable_obj(*args, **kwargs)
    
    # ========================================================================
    # Data structure assertions
    # ========================================================================
    
    def assert_linked_list_equal(self, actual: Optional[ListNode], 
                                  expected: List[int], msg: str = ""):
        """
        Assert that linked list matches expected list of values.
        
        Args:
            actual: Linked list head node
            expected: List of expected values
            msg: Optional error message
        """
        actual_list = linked_list_to_list(actual)
        assert actual_list == expected, msg or f"Expected {expected}, got {actual_list}"
    
    def assert_tree_equal(self, actual: Optional[TreeNode],
                         expected: List[Any], msg: str = ""):
        """
        Assert that binary tree matches expected level-order list.
        
        Args:
            actual: Tree root node
            expected: List of expected values in level-order
            msg: Optional error message
        """
        actual_list = tree_to_list(actual)
        assert actual_list == expected, msg or f"Expected {expected}, got {actual_list}"
    
    def assert_sorted(self, arr: List[Any], msg: str = ""):
        """Assert that array is sorted in ascending order."""
        assert arr == sorted(arr), msg or f"Array not sorted: {arr}"
    
    def assert_length(self, container: Any, expected_length: int, msg: str = ""):
        """Assert that container has expected length."""
        actual_length = len(container)
        assert actual_length == expected_length, \
            msg or f"Expected length {expected_length}, got {actual_length}"
    
    # ========================================================================
    # Test data generators
    # ========================================================================
    
    def generate_array(self, size: int, start: int = 0) -> List[int]:
        """Generate array of sequential integers."""
        return list(range(start, start + size))
    
    def generate_sorted_array(self, size: int) -> List[int]:
        """Generate sorted array."""
        return self.generate_array(size)
    
    def generate_reverse_sorted_array(self, size: int) -> List[int]:
        """Generate reverse sorted array."""
        return list(range(size - 1, -1, -1))
    
    def generate_random_array(self, size: int, min_val: int = 0, 
                             max_val: int = 100) -> List[int]:
        """Generate array with random values."""
        import random
        return [random.randint(min_val, max_val) for _ in range(size)]
    
    # ========================================================================
    # Utility methods
    # ========================================================================
    
    def time_execution(self, func, *args, **kwargs) -> tuple:
        """
        Time the execution of a function.
        
        Returns:
            Tuple of (result, execution_time_in_seconds)
        """
        import time
        start = time.time()
        result = func(*args, **kwargs)
        elapsed = time.time() - start
        return result, elapsed
    
    def assert_time_complexity(self, func, input_size: int, 
                              max_time: float, *args, **kwargs):
        """
        Assert that function completes within expected time.
        
        Args:
            func: Function to test
            input_size: Size of input
            max_time: Maximum allowed time in seconds
        """
        _, elapsed = self.time_execution(func, *args, **kwargs)
        assert elapsed <= max_time, \
            f"Function took {elapsed:.4f}s, expected <= {max_time}s for input size {input_size}"
    
    def print_test_info(self, message: str):
        """Print test information (useful for debugging)."""
        print(f"\n📝 {message}")
    
    def skip_test(self, reason: str):
        """Skip current test with reason."""
        pytest.skip(reason)
    
    def mark_slow(self):
        """Mark current test as slow."""
        pytest.mark.slow()


class BaseArrayTest(BaseTest):
    """Base class specifically for array/list tests."""
    
    def assert_array_equal(self, actual: List[Any], expected: List[Any]):
        """Assert arrays are equal."""
        self.assert_equal(actual, expected)
    
    def assert_array_contains(self, arr: List[Any], item: Any):
        """Assert array contains item."""
        self.assert_in(item, arr)


class BaseLinkedListTest(BaseTest):
    """Base class specifically for linked list tests."""
    
    def create_list(self, values: List[int]) -> Optional[ListNode]:
        """Create linked list from values."""
        from data_structures import create_linked_list
        return create_linked_list(values)
    
    def list_to_array(self, head: Optional[ListNode]) -> List[int]:
        """Convert linked list to array."""
        return linked_list_to_list(head)


class BaseTreeTest(BaseTest):
    """Base class specifically for tree tests."""
    
    def create_tree(self, values: List[Any]) -> Optional[TreeNode]:
        """Create binary tree from level-order values."""
        from data_structures import create_binary_tree
        return create_binary_tree(values)
    
    def tree_to_array(self, root: Optional[TreeNode]) -> List[Any]:
        """Convert tree to level-order array."""
        return tree_to_list(root)
