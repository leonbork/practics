"""Tests for System Design problems."""

import pytest
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from problems.system_design import (
    S3API,
    retrieve_all_files_naive,
    retrieve_all_files_optimized,
    retrieve_all_files_with_rate_limiting
)


class TestS3API:
    """Test the mock S3 API."""
    
    @pytest.mark.system_design
    @pytest.mark.api
    def test_list_files_basic(self):
        files = ["file1.txt", "file2.txt", "folder/file3.txt"]
        api = S3API(files)
        
        result = api.list_files()
        assert len(result) == 3
        assert "file1.txt" in result
    
    @pytest.mark.system_design
    @pytest.mark.api
    def test_list_files_with_prefix(self):
        files = ["file1.txt", "folder/file2.txt", "folder/file3.txt"]
        api = S3API(files)
        
        result = api.list_files(prefix="folder/")
        assert len(result) == 2
        assert all(f.startswith("folder/") for f in result)
    
    @pytest.mark.system_design
    @pytest.mark.api
    def test_get_file(self):
        files = ["test.txt"]
        api = S3API(files)
        
        content = api.get_file("test.txt")
        assert content is not None
        assert b"test.txt" in content
    
    @pytest.mark.system_design
    @pytest.mark.api
    def test_get_file_not_found(self):
        files = ["test.txt"]
        api = S3API(files)
        
        content = api.get_file("nonexistent.txt")
        assert content is None
    
    @pytest.mark.system_design
    @pytest.mark.api
    def test_batch_get_files(self):
        files = ["file1.txt", "file2.txt", "file3.txt"]
        api = S3API(files)
        
        result = api.batch_get_files(["file1.txt", "file2.txt"])
        assert len(result) == 2
        assert "file1.txt" in result
        assert "file2.txt" in result


class TestRetrievalStrategies:
    """Test different file retrieval strategies."""
    
    def setup_method(self):
        """Create test files for each test."""
        self.test_files = [f"file{i}.txt" for i in range(20)]
        self.api = S3API(self.test_files, max_requests_per_second=100)
    
    @pytest.mark.system_design
    @pytest.mark.optimization
    @pytest.mark.medium
    def test_naive_retrieval(self):
        result = retrieve_all_files_naive(self.api)
        
        assert len(result) == 20
        assert all(f"file{i}.txt" in result for i in range(20))
    
    @pytest.mark.system_design
    @pytest.mark.optimization
    @pytest.mark.medium
    def test_optimized_retrieval(self):
        result = retrieve_all_files_optimized(self.api)
        
        assert len(result) == 20
        assert all(f"file{i}.txt" in result for i in range(20))
    
    @pytest.mark.system_design
    @pytest.mark.optimization
    @pytest.mark.medium
    def test_optimized_is_more_efficient(self):
        """Verify optimized approach makes fewer API calls."""
        # Reset request counters
        api_naive = S3API(self.test_files, max_requests_per_second=100)
        api_optimized = S3API(self.test_files, max_requests_per_second=100)
        
        retrieve_all_files_naive(api_naive)
        naive_calls = api_naive.request_count
        
        retrieve_all_files_optimized(api_optimized)
        optimized_calls = api_optimized.request_count
        
        # Optimized should make significantly fewer calls
        # Naive: 1 (list) + 20 (get each file) = 21 calls
        # Optimized: 1 (list) + 2 (batch of 10 + batch of 10) = 3 calls
        assert optimized_calls < naive_calls
        assert optimized_calls <= 3  # Should be around 3 calls
    
    @pytest.mark.system_design
    @pytest.mark.optimization
    @pytest.mark.medium
    def test_retrieval_with_prefix(self):
        files_with_folders = [
            "folder1/file1.txt",
            "folder1/file2.txt",
            "folder2/file3.txt"
        ]
        api = S3API(files_with_folders, max_requests_per_second=100)
        
        result = retrieve_all_files_optimized(api, prefix="folder1/")
        
        assert len(result) == 2
        assert "folder1/file1.txt" in result
        assert "folder1/file2.txt" in result
        assert "folder2/file3.txt" not in result
    
    @pytest.mark.system_design
    @pytest.mark.optimization
    @pytest.mark.easy
    def test_empty_bucket(self):
        api = S3API([], max_requests_per_second=100)
        
        result = retrieve_all_files_optimized(api)
        
        assert len(result) == 0
        assert result == {}
    
    @pytest.mark.system_design
    @pytest.mark.optimization
    @pytest.mark.medium
    def test_large_file_set(self):
        """Test with more than 100 files (API limits to 100)."""
        large_file_set = [f"file{i}.txt" for i in range(150)]
        api = S3API(large_file_set, max_requests_per_second=200)
        
        result = retrieve_all_files_optimized(api)
        
        # API limits list_files to 100 results, so we get 100 files
        assert len(result) == 100
