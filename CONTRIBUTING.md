# Contributing Guide

## 🚀 Getting Started

### Setup Development Environment

```bash
# Clone the repository
git clone <repo-url>
cd practics

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
make install-dev
# or
pip install -r requirements.txt
```

## 🧪 Running Tests

### Quick Commands

```bash
# Run all tests
make test

# Run with coverage
make test-coverage

# Run fast tests only
make test-fast

# Run specific category
pytest -m arrays
pytest -m dp
```

### Using the Test Runner

```bash
# All tests
./run_tests.sh all

# With coverage
./run_tests.sh coverage

# Specific difficulty
./run_tests.sh easy
./run_tests.sh medium

# Generate HTML report
./run_tests.sh report
```

## 📝 Adding New Problems

### 1. Create Problem File

```bash
# Create new problem file
touch problems/arrays_strings/new_problem.py
```

### 2. Implement Solution

```python
"""New Problem implementation."""

from typing import List

def new_problem(arr: List[int]) -> int:
    """
    Problem description.
    
    Args:
        arr: Input array
        
    Returns:
        Result
        
    Time Complexity: O(n)
    Space Complexity: O(1)
    
    Example:
        >>> new_problem([1, 2, 3])
        6
    """
    # Implementation
    pass
```

### 3. Update __init__.py

```python
# problems/arrays_strings/__init__.py
from .new_problem import new_problem

__all__ = [
    # ... existing
    'new_problem',
]
```

### 4. Create Tests

```python
# tests/test_arrays_strings.py
from tests.base_test import BaseArrayTest

class TestNewProblem(BaseArrayTest):
    @pytest.mark.arrays
    @pytest.mark.medium
    def test_basic(self):
        result = new_problem([1, 2, 3])
        self.assert_equal(result, 6)
```

### 5. Run Tests

```bash
pytest tests/test_arrays_strings.py::TestNewProblem -v
```

## 🎯 Code Quality

### Formatting

```bash
# Format code
make format

# Check formatting
black --check problems data_structures tests
```

### Linting

```bash
# Run linters
make lint

# Fix issues
flake8 problems data_structures tests
```

### Type Checking

```bash
# Run type checker
make type-check
```

## 📊 Coverage

### Generate Coverage Report

```bash
# HTML report
make test-coverage
open htmlcov/index.html

# Terminal report
pytest --cov=problems --cov-report=term-missing
```

### Coverage Goals

- Minimum: 80% coverage
- Target: 90%+ coverage
- All new code should have tests

## 🔧 Best Practices

### Test Organization

1. **One test file per problem category**
2. **One test class per problem**
3. **Multiple test methods per class**
4. **Use descriptive test names**

### Test Naming

```python
# Good
def test_two_sum_with_duplicates(self):
    pass

def test_two_sum_no_solution(self):
    pass

# Bad
def test_1(self):
    pass

def test_case(self):
    pass
```

### Using Markers

```python
@pytest.mark.arrays      # Category
@pytest.mark.hash_map    # Technique
@pytest.mark.medium      # Difficulty
def test_something(self):
    pass
```

### Using Base Classes

```python
from tests.base_test import BaseArrayTest

class TestMyProblem(BaseArrayTest):
    def test_with_helpers(self):
        arr = self.generate_array(10)
        self.assert_sorted(sorted(arr))
```

## 🐛 Debugging

### Run Single Test

```bash
pytest tests/test_arrays_strings.py::TestTwoSum::test_basic -v
```

### Show Print Statements

```bash
pytest -s
```

### Drop into Debugger

```python
def test_debug(self):
    import pdb; pdb.set_trace()
    result = my_function()
```

## 📈 Performance Testing

### Benchmark Tests

```python
def test_performance(benchmark):
    result = benchmark(expensive_function, arg1, arg2)
    assert result == expected
```

### Time Assertions

```python
from tests.base_test import BaseTest

class TestPerformance(BaseTest):
    def test_fast_enough(self):
        self.assert_time_complexity(
            my_function,
            input_size=10000,
            max_time=0.1
        )
```

## 🔄 CI/CD

Tests run automatically on:
- Push to main/develop
- Pull requests
- Manual workflow dispatch

### Local CI Simulation

```bash
# Run all checks like CI
make lint
make type-check
make test-coverage
```

## 📚 Resources

- [pytest documentation](https://docs.pytest.org/)
- [Coverage.py](https://coverage.readthedocs.io/)
- [Python testing best practices](https://docs.python-guide.org/writing/tests/)

## ❓ Getting Help

- Check existing tests for examples
- Read test documentation in `tests/README.md`
- Review base test classes in `tests/base_test.py`
- Look at fixtures in `tests/conftest.py`
