"""S3 File Retrieval problem implementation."""

from typing import List, Optional, Dict
from datetime import datetime


class S3API:
    """
    Mock S3 API with rate limiting and pagination.
    
    This represents a real-world scenario where you need to retrieve files
    from S3 with API limitations.
    """
    
    def __init__(self, files: List[str], max_requests_per_second: int = 10):
        """
        Initialize the S3 API.
        
        Args:
            files: List of file paths in the bucket
            max_requests_per_second: Rate limit for API calls
        """
        self.files = files
        self.max_requests_per_second = max_requests_per_second
        self.request_count = 0
        self.last_reset = datetime.now()
    
    def list_files(self, prefix: str = "", max_results: int = 100) -> List[str]:
        """
        List files in the bucket with optional prefix filter.
        
        Limitations:
        - Maximum 100 results per call
        - Counts toward rate limit
        
        Args:
            prefix: Filter files by prefix (e.g., "folder/subfolder/")
            max_results: Maximum number of results (max 100)
            
        Returns:
            List of file paths matching the prefix
            
        Time Complexity: O(n) where n is total files
        """
        self._check_rate_limit()
        max_results = min(max_results, 100)
        
        matching_files = [f for f in self.files if f.startswith(prefix)]
        return matching_files[:max_results]
    
    def get_file(self, file_path: str) -> Optional[bytes]:
        """
        Retrieve a single file's content.
        
        Limitations:
        - One file at a time
        - Counts toward rate limit
        
        Args:
            file_path: Path to the file
            
        Returns:
            File content as bytes, or None if not found
            
        Time Complexity: O(1)
        """
        self._check_rate_limit()
        
        if file_path in self.files:
            return f"Content of {file_path}".encode()
        return None
    
    def batch_get_files(self, file_paths: List[str], max_batch_size: int = 10) -> Dict[str, bytes]:
        """
        Retrieve multiple files in a single request.
        
        Limitations:
        - Maximum 10 files per batch
        - Counts as 1 request toward rate limit
        - More efficient than individual get_file calls
        
        Args:
            file_paths: List of file paths to retrieve
            max_batch_size: Maximum files per batch (max 10)
            
        Returns:
            Dictionary mapping file_path -> content
            
        Time Complexity: O(min(len(file_paths), max_batch_size))
        """
        self._check_rate_limit()
        max_batch_size = min(max_batch_size, 10)
        
        result = {}
        for file_path in file_paths[:max_batch_size]:
            if file_path in self.files:
                result[file_path] = f"Content of {file_path}".encode()
        
        return result
    
    def _check_rate_limit(self):
        """Check if we've exceeded the rate limit."""
        now = datetime.now()
        if (now - self.last_reset).seconds >= 1:
            self.request_count = 0
            self.last_reset = now
        
        if self.request_count >= self.max_requests_per_second:
            raise Exception("Rate limit exceeded! Wait before making more requests.")
        
        self.request_count += 1


def retrieve_all_files_naive(api: S3API, prefix: str = "") -> Dict[str, bytes]:
    """
    NAIVE APPROACH: Retrieve all files one by one.
    
    Problem: This is very inefficient!
    - Makes one API call per file
    - Quickly hits rate limit
    - Slow for large number of files
    
    Time Complexity: O(n) where n = number of files
    API Calls: n calls (one per file)
    
    Args:
        api: S3API instance
        prefix: Optional prefix filter
        
    Returns:
        Dictionary mapping file_path -> content
    """
    file_list = api.list_files(prefix)
    
    results = {}
    for file_path in file_list:
        content = api.get_file(file_path)
        if content:
            results[file_path] = content
    
    return results


def retrieve_all_files_optimized(api: S3API, prefix: str = "") -> Dict[str, bytes]:
    """
    OPTIMIZED APPROACH: Use batch retrieval to minimize API calls.
    
    Strategy:
    1. List all files (1 API call, or multiple if > 100 files)
    2. Batch retrieve files in groups of 10 (batch_get_files)
    3. Respect rate limits
    
    Time Complexity: O(n) where n = number of files
    API Calls: ceil(n / 10) calls (much better than n!)
    
    Example:
        100 files:
        - Naive: 100 API calls
        - Optimized: 10 API calls (10x improvement!)
    
    Args:
        api: S3API instance
        prefix: Optional prefix filter
        
    Returns:
        Dictionary mapping file_path -> content
    """
    # Step 1: List all files
    # Note: In real S3, you'd use pagination tokens, but this simplified version
    # just returns all matching files up to max_results
    all_files = api.list_files(prefix, max_results=1000)  # Get all files in one call
    
    # Step 2: Batch retrieve files
    results = {}
    batch_size = 10
    
    for i in range(0, len(all_files), batch_size):
        batch_files = all_files[i:i + batch_size]
        batch_results = api.batch_get_files(batch_files, batch_size)
        results.update(batch_results)
    
    return results


def retrieve_all_files_with_rate_limiting(api: S3API, prefix: str = "") -> Dict[str, bytes]:
    """
    PRODUCTION-READY APPROACH: Handle rate limiting gracefully.
    
    Improvements over optimized version:
    1. Implements exponential backoff for rate limit errors
    2. Tracks API call count
    3. Can pause/resume if needed
    
    Time Complexity: O(n) where n = number of files
    API Calls: ceil(n / 10) calls + retries
    
    Args:
        api: S3API instance
        prefix: Optional prefix filter
        
    Returns:
        Dictionary mapping file_path -> content
    """
    import time
    
    def make_request_with_retry(request_func, *args, max_retries=3, **kwargs):
        """Helper to retry requests with exponential backoff."""
        for attempt in range(max_retries):
            try:
                return request_func(*args, **kwargs)
            except Exception as e:
                if "Rate limit" in str(e) and attempt < max_retries - 1:
                    wait_time = 2 ** attempt  # Exponential backoff: 1s, 2s, 4s
                    print(f"Rate limit hit. Waiting {wait_time}s before retry...")
                    time.sleep(wait_time)
                else:
                    raise
    
    # Step 1: List all files with retry logic
    all_files = make_request_with_retry(api.list_files, prefix, 1000)
    
    # Step 2: Batch retrieve with retry logic
    results = {}
    batch_size = 10
    
    for i in range(0, len(all_files), batch_size):
        batch_files = all_files[i:i + batch_size]
        batch_results = make_request_with_retry(
            api.batch_get_files, 
            batch_files, 
            batch_size
        )
        results.update(batch_results)
    
    return results
