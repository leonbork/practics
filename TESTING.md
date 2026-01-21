# Running Tests with Markers

## 🎯 Overview

All tests are now annotated with pytest markers for easy filtering and organization.

## 📋 Available Markers

### Problem Categories
- `arrays` - Array problems
- `strings` - String problems
- `linked_list` - Linked list problems
- `tree` - Tree problems
- `dp` - Dynamic programming problems
- `sorting` - Sorting algorithms
- `searching` - Searching algorithms
- `system_design` - System design problems

### Techniques & Patterns
- `hash_map` - Hash map/dictionary usage
- `sliding_window` - Sliding window technique
- `two_pointer` - Two pointer technique
- `dfs` - Depth-first search
- `binary_search` - Binary search
- `divide_conquer` - Divide and conquer
- `optimization` - Optimization problems
- `api` - API design/usage

### Difficulty Levels
- `easy` - Easy problems
- `medium` - Medium problems
- `hard` - Hard problems

## 🚀 Running Tests

### Run All Tests
```bash
pytest
```

### Run by Category
```bash
# Run only array problems
pytest -m arrays

# Run only string problems
pytest -m strings

# Run only linked list problems
pytest -m linked_list

# Run only tree problems
pytest -m tree

# Run only dynamic programming problems
pytest -m dp

# Run only sorting problems
pytest -m sorting

# Run only system design problems
pytest -m system_design
```

### Run by Technique
```bash
# Run all hash map problems
pytest -m hash_map

# Run all sliding window problems
pytest -m sliding_window

# Run all two pointer problems
pytest -m two_pointer

# Run all DFS problems
pytest -m dfs

# Run all divide and conquer problems
pytest -m divide_conquer
```

### Run by Difficulty
```bash
# Run only easy problems
pytest -m easy

# Run only medium problems
pytest -m medium

# Run only hard problems
pytest -m hard
```

### Combine Markers
```bash
# Run easy array problems
pytest -m "arrays and easy"

# Run medium or hard problems
pytest -m "medium or hard"

# Run all hash map problems that are easy
pytest -m "hash_map and easy"

# Run arrays or strings that are medium
pytest -m "(arrays or strings) and medium"

# Run everything except system design
pytest -m "not system_design"
```

### Run Specific Test File
```bash
pytest tests/test_arrays_strings.py
pytest tests/test_linked_lists.py
pytest tests/test_trees_graphs.py
pytest tests/test_dynamic_programming.py
pytest tests/test_sorting_searching.py
pytest tests/test_system_design.py
```

### Run with Coverage
```bash
# Run all tests with coverage
pytest --cov=problems --cov=data_structures

# Run specific category with coverage
pytest -m arrays --cov=problems.arrays_strings
```

### Verbose Output
```bash
# Show test names and results
pytest -v

# Show even more detail
pytest -vv

# Show print statements
pytest -s
```

## 📊 Examples

### Practice Easy Problems
```bash
pytest -m easy -v
```

### Practice Medium Arrays
```bash
pytest -m "arrays and medium" -v
```

### Practice All Hash Map Techniques
```bash
pytest -m hash_map -v
```

### Practice Interview Prep (Easy + Medium)
```bash
pytest -m "easy or medium" -v
```

### List All Markers
```bash
pytest --markers
```

## 💡 Tips

1. **Start with easy problems**: `pytest -m easy`
2. **Focus on one category**: `pytest -m arrays`
3. **Practice specific techniques**: `pytest -m sliding_window`
4. **Gradually increase difficulty**: `pytest -m easy`, then `pytest -m medium`
5. **Use verbose mode** to see which tests run: `pytest -v`

## 🎓 Study Plan Example

```bash
# Week 1: Easy arrays and strings
pytest -m "(arrays or strings) and easy"

# Week 2: Easy linked lists and trees
pytest -m "(linked_list or tree) and easy"

# Week 3: Medium arrays and strings
pytest -m "(arrays or strings) and medium"

# Week 4: Dynamic programming
pytest -m dp

# Week 5: System design
pytest -m system_design
```

Happy practicing! 🚀
