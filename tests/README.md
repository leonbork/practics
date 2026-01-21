# Test Infrastructure Guide

## 📚 Overview

The project now includes professional test infrastructure:
- `conftest.py` - Shared fixtures and pytest configuration
- `base_test.py` - Base test classes with common functionality

## 🔧 conftest.py

### What It Provides

**Fixtures:**
- `sample_array` - Pre-made array `[1, 2, 3, 4, 5]`
- `empty_array` - Empty array `[]`
- `sample_linked_list` - Pre-made linked list
- `sample_binary_tree` - Pre-made binary tree
- `sample_string` / `empty_string` - String fixtures
- `cleanup_temp_data` - Auto-cleanup for temporary data
- `benchmark_timer` - Performance timing

**Hooks:**
- `pytest_configure` - Custom pytest configuration
- `pytest_collection_modifyitems` - Modify test collection
- `pytest_runtest_setup/teardown` - Per-test hooks

**Helpers:**
- `assert_linked_lists_equal()` - Compare linked lists
- `assert_trees_equal()` - Compare binary trees

### Usage Examples

```python
def test_with_fixture(sample_array):
    """Use pre-made test data."""
    assert len(sample_array) == 5
    assert sample_array[0] == 1

def test_with_cleanup(cleanup_temp_data):
    """Automatic cleanup after test."""
    temp_data = cleanup_temp_data
    temp_data.append("test")
    # Cleaned up automatically

def test_with_timer(benchmark_timer):
    """Benchmark performance."""
    with benchmark_timer("my operation"):
        result = expensive_operation()
```

## 🎯 base_test.py

### Base Classes

**`BaseTest`** - General purpose base class
- Assertion helpers
- Test data generators
- Utility methods

**`BaseArrayTest`** - For array/list tests
- Array-specific assertions

**`BaseLinkedListTest`** - For linked list tests
- List creation helpers
- List conversion utilities

**`BaseTreeTest`** - For tree tests
- Tree creation helpers
- Tree conversion utilities

### Usage Examples

```python
from tests.base_test import BaseTest, BaseArrayTest

class TestMyProblem(BaseTest):
    """Inherit common functionality."""
    
    def setup_test(self):
        """Custom setup before each test."""
        self.test_data = [1, 2, 3]
    
    def teardown_test(self):
        """Custom cleanup after each test."""
        self.test_data = None
    
    def test_something(self):
        # Use inherited methods
        self.assert_equal(2 + 2, 4)
        self.assert_true(True)
        self.assert_in(2, self.test_data)

class TestArrayProblem(BaseArrayTest):
    """Array-specific base class."""
    
    def test_array(self):
        arr = self.generate_array(5)
        self.assert_sorted(sorted(arr))
        self.assert_length(arr, 5)
```

### Available Assertions

```python
# Basic assertions
self.assert_equal(actual, expected)
self.assert_not_equal(actual, expected)
self.assert_true(value)
self.assert_false(value)
self.assert_none(value)
self.assert_not_none(value)
self.assert_in(item, container)
self.assert_not_in(item, container)

# Data structure assertions
self.assert_linked_list_equal(list_head, [1, 2, 3])
self.assert_tree_equal(tree_root, [1, 2, 3])
self.assert_sorted([1, 2, 3])
self.assert_length(container, 5)

# Exception assertions
self.assert_raises(ValueError, func, arg1, arg2)
```

### Data Generators

```python
# Generate test data
arr = self.generate_array(10)  # [0, 1, 2, ..., 9]
arr = self.generate_sorted_array(5)  # [0, 1, 2, 3, 4]
arr = self.generate_reverse_sorted_array(5)  # [4, 3, 2, 1, 0]
arr = self.generate_random_array(10, 0, 100)  # Random values
```

### Utilities

```python
# Time execution
result, time_taken = self.time_execution(my_func, arg1, arg2)

# Assert time complexity
self.assert_time_complexity(my_func, input_size=1000, max_time=0.1)

# Debug output
self.print_test_info("Testing edge case...")

# Skip test
self.skip_test("Not implemented yet")
```

## 🚀 Migration Example

### Before (without base class)
```python
class TestTwoSum:
    def test_basic(self):
        assert two_sum([2, 7, 11, 15], 9) == [0, 1]
```

### After (with base class)
```python
from tests.base_test import BaseArrayTest

class TestTwoSum(BaseArrayTest):
    def test_basic(self):
        arr = self.generate_array(4, start=2)  # [2, 3, 4, 5]
        result = two_sum(arr, 5)
        self.assert_not_none(result)
        self.assert_length(result, 2)
```

## 📊 Benefits

1. **Reusable Code**: Common functionality in one place
2. **Cleaner Tests**: Less boilerplate in each test
3. **Consistency**: Same patterns across all tests
4. **Easier Debugging**: Built-in helpers and utilities
5. **Better Assertions**: More descriptive error messages
6. **Automatic Cleanup**: No memory leaks or state pollution

## 🎓 Best Practices

1. **Use fixtures** for common test data
2. **Inherit from base classes** for common functionality
3. **Override setup_test/teardown_test** for custom logic
4. **Use assertion helpers** for better error messages
5. **Use cleanup fixtures** to prevent state pollution
6. **Benchmark critical paths** with timer fixture

## 📝 Example: Complete Test Class

```python
from tests.base_test import BaseArrayTest

class TestProductExceptSelf(BaseArrayTest):
    """Test with base class functionality."""
    
    def setup_test(self):
        """Setup before each test."""
        self.test_cases = [
            ([1, 2, 3, 4], [24, 12, 8, 6]),
            ([0, 1, 2, 3], [6, 0, 0, 0]),
        ]
    
    @pytest.mark.arrays
    @pytest.mark.medium
    def test_basic(self):
        for input_arr, expected in self.test_cases:
            result = product_except_self(input_arr)
            self.assert_array_equal(result, expected)
    
    @pytest.mark.arrays
    @pytest.mark.medium
    def test_performance(self):
        large_arr = self.generate_array(10000)
        self.assert_time_complexity(
            product_except_self,
            input_size=10000,
            max_time=0.1,
            large_arr
        )
```

Happy testing! 🧪
