# S3 File Retrieval Problem - Quick Guide

## 🎯 Problem Summary

You're given an S3 API with limitations and need to retrieve files efficiently.

## 📋 API Signatures

```python
class S3API:
    def list_files(prefix: str = "", max_results: int = 100) -> List[str]:
        """List files. Max 100 results. Counts toward rate limit."""
    
    def get_file(file_path: str) -> Optional[bytes]:
        """Get one file. Counts toward rate limit."""
    
    def batch_get_files(file_paths: List[str], max_batch_size: int = 10) -> dict:
        """Get up to 10 files in one call. Counts as 1 request."""
```

**Limitations:**
- `list_files`: Max 100 results per call
- `batch_get_files`: Max 10 files per batch
- Rate limit: 10 requests/second

## 💡 Solution Approaches

### ❌ Naive (Bad)
```python
files = api.list_files()
for file in files:
    content = api.get_file(file)  # One call per file!
```
**Problem:** 100 files = 101 API calls (1 list + 100 get)

### ✅ Optimized (Good)
```python
files = api.list_files()
for i in range(0, len(files), 10):
    batch = files[i:i+10]
    results = api.batch_get_files(batch)  # 10 files per call!
```
**Better:** 100 files = 11 API calls (1 list + 10 batches)

### 🚀 Production-Ready (Best)
```python
# Add retry logic with exponential backoff
# Handle rate limiting gracefully
# See full implementation in the code
```

## 📊 Performance Comparison

| Files | Naive | Optimized | Improvement |
|-------|-------|-----------|-------------|
| 10    | 11    | 2         | 5.5x        |
| 100   | 101   | 11        | 9.2x        |
| 1000  | 1001  | 101       | 9.9x        |

## 🎓 Interview Tips

1. **Ask clarifying questions:**
   - How many files?
   - What are rate limits?
   - Can we use batch operations?
   - Is there pagination?

2. **Start simple, then optimize:**
   - First: Working solution (naive)
   - Then: Identify bottleneck (too many calls)
   - Finally: Apply optimization (batching)

3. **Discuss trade-offs:**
   - Memory vs. speed
   - Simplicity vs. efficiency
   - Error handling vs. complexity

4. **Consider edge cases:**
   - Empty bucket
   - Rate limit exceeded
   - Network failures
   - Very large files

## 🔑 Key Insights

- **Batching reduces API calls by 10x**
- **Rate limiting must be handled in production**
- **Always ask about API constraints first**
- **Optimize progressively, not prematurely**

## 📝 Files Created

- [`problems/system_design/__init__.py`](file:///Users/leonb/Projects/Python/practics/problems/system_design/__init__.py) - Full implementation with 3 approaches
- [`tests/test_system_design.py`](file:///Users/leonb/Projects/Python/practics/tests/test_system_design.py) - 11 passing tests

Run tests: `./venv/bin/pytest tests/test_system_design.py -v`
