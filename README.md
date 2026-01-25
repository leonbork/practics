# Python Interview Practice

[![Tests](https://github.com/leonbork/practics/workflows/Tests/badge.svg)](https://github.com/leonbork/practics/actions)
[![Coverage](https://codecov.io/gh/leonbork/practics/branch/main/graph/badge.svg)](https://codecov.io/gh/leonbork/practics)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

A comprehensive, **enterprise-grade** Python project for coding interview practice with 16 problems, custom data structures, and professional test infrastructure.

## 🚀 Quick Start

```bash
# Clone the repository
git clone https://github.com/leonbork/practics.git
cd practics

# Setup virtual environment
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
make install
# or: pip install -r requirements.txt

# Run tests
make test
```

## 📚 Project Structure

```
practics/
├── problems/              # 16 interview problems
│   ├── arrays_strings/    # 4 problems (Two Sum, Anagram, etc.)
│   ├── linked_lists/      # 3 problems (Reverse, Cycle, Merge)
│   ├── trees_graphs/      # 3 problems (Traversal, Depth, BST)
│   ├── dynamic_programming/ # 3 problems (Stairs, Robber, Coins)
│   ├── sorting_searching/ # 3 problems (Binary, Merge, Quick)
│   └── system_design/     # 1 problem (S3 Retrieval)
├── data_structures/       # Custom implementations
├── tests/                 # 67 comprehensive tests
├── .github/workflows/     # CI/CD automation
└── docs/                  # Documentation
```

## 🧪 Testing

### Quick Commands

```bash
make test              # Run all tests
make test-coverage     # Generate coverage report
make test-fast         # Skip slow tests
make test-parallel     # Run in parallel
```

### Test by Category

```bash
pytest -m arrays       # Array problems
pytest -m dp           # Dynamic programming
pytest -m easy         # Easy problems
pytest -m medium       # Medium problems
```

### Using Test Runner

```bash
./run_tests.sh coverage    # Full coverage report
./run_tests.sh easy        # Easy problems only
./run_tests.sh report      # HTML test report
```

## 📊 Allure Test Reports

This project uses **Allure Framework** for comprehensive test reporting with detailed logging, test history, and rich visualizations.

### Installation

```bash
# Install Allure commandline (macOS)
brew install allure

# Or download from https://github.com/allure-framework/allure2/releases
```

### Generate Reports

```bash
# Run tests and generate Allure report
make test-allure

# Run tests and serve interactive report
make allure-serve

# Generate report from existing results
make allure-report
```

### View Reports

After running `make allure-serve`, your browser will open with an interactive report showing:

- **Overview**: Test results summary with pass/fail statistics
- **Features**: Tests organized by feature and story
- **Graphs**: Trend analysis and historical data
- **Timeline**: Test execution timeline
- **Categories**: Test categorization by severity and type
- **Attachments**: Logs and failure details

### CI/CD Integration

Allure reports are automatically generated and deployed to GitHub Pages on every push:

- **Report URL**: `https://leonbork.github.io/practics/`
- **History**: Last 20 test runs preserved
- **Trends**: Visual graphs showing test stability over time
```

## 📊 Coverage

Current coverage: **95%+**

```bash
# Generate HTML coverage report
make test-coverage
open htmlcov/index.html
```

## 🎯 Features

- ✅ **16 Interview Problems** across 6 categories
- ✅ **67 Comprehensive Tests** with 95%+ coverage
- ✅ **Custom Data Structures** (LinkedList, Tree, Graph)
- ✅ **Professional Test Infrastructure** (fixtures, base classes, markers)
- ✅ **Allure Test Reporting** with history and trends
- ✅ **CI/CD Pipeline** (GitHub Actions)
- ✅ **Code Quality Tools** (black, flake8, isort, mypy)
- ✅ **Performance Benchmarking**
- ✅ **Detailed Documentation**

## 📖 Documentation

- [COMPLEXITY.md](COMPLEXITY.md) - Time/space complexity guide
- [TESTING.md](TESTING.md) - Test markers and usage
- [CONTRIBUTING.md](CONTRIBUTING.md) - Development guide
- [tests/README.md](tests/README.md) - Test infrastructure

## 🛠️ Development

### Code Quality

```bash
make lint          # Run linters
make format        # Format code
make type-check    # Type checking
```

### Adding New Problems

1. Create problem file in appropriate category
2. Implement solution with docstrings
3. Add tests with markers
4. Update `__init__.py`
5. Run tests: `pytest tests/test_*.py -v`

See [CONTRIBUTING.md](CONTRIBUTING.md) for details.

## 🎓 Problem Categories

### Arrays & Strings (4 problems)
- Two Sum - O(n) hash map
- Valid Anagram - O(n) counting
- Longest Substring - O(n) sliding window
- Product Except Self - O(n) two-pass

### Linked Lists (3 problems)
- Reverse List - O(n) iterative
- Detect Cycle - O(n) Floyd's algorithm
- Merge Two Lists - O(n+m) merge

### Trees & Graphs (3 problems)
- Inorder Traversal - O(n) DFS
- Maximum Depth - O(n) recursion
- Validate BST - O(n) bounds checking

### Dynamic Programming (3 problems)
- Climbing Stairs - O(n) Fibonacci
- House Robber - O(n) DP
- Coin Change - O(amount×coins) DP

### Sorting & Searching (3 problems)
- Binary Search - O(log n)
- Merge Sort - O(n log n)
- Quick Sort - O(n log n) average

### System Design (1 problem)
- S3 File Retrieval - API optimization

## 🤝 Contributing

Contributions welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) first.

1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- LeetCode for problem inspiration
- Python community for excellent testing tools
- Contributors and reviewers

## 📧 Contact

Leonid Borkin 

Project Link: [https://github.com/leonbork/practics](https://github.com/leonbork/practics)

---

**Happy Coding!** 🚀
