"""Tests for Sorting and Searching problems."""

import pytest
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from problems.sorting_searching import binary_search, merge_sort, quick_sort


class TestBinarySearch:
    @pytest.mark.searching
    @pytest.mark.binary_search
    @pytest.mark.easy
    def test_found(self):
        assert binary_search([1, 2, 3, 4, 5], 3) == 2
    
    @pytest.mark.searching
    @pytest.mark.binary_search
    @pytest.mark.easy
    def test_not_found(self):
        assert binary_search([1, 2, 3, 4, 5], 6) == -1
    
    @pytest.mark.searching
    @pytest.mark.binary_search
    @pytest.mark.easy
    def test_first_element(self):
        assert binary_search([1, 2, 3, 4, 5], 1) == 0
    
    @pytest.mark.searching
    @pytest.mark.binary_search
    @pytest.mark.easy
    def test_last_element(self):
        assert binary_search([1, 2, 3, 4, 5], 5) == 4


class TestMergeSort:
    @pytest.mark.sorting
    @pytest.mark.divide_conquer
    @pytest.mark.medium
    def test_basic(self):
        assert merge_sort([5, 2, 8, 1, 9]) == [1, 2, 5, 8, 9]
    
    @pytest.mark.sorting
    @pytest.mark.divide_conquer
    @pytest.mark.medium
    def test_already_sorted(self):
        assert merge_sort([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]
    
    @pytest.mark.sorting
    @pytest.mark.divide_conquer
    @pytest.mark.medium
    def test_reverse_sorted(self):
        assert merge_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]
    
    @pytest.mark.sorting
    @pytest.mark.divide_conquer
    @pytest.mark.medium
    def test_duplicates(self):
        assert merge_sort([3, 1, 4, 1, 5, 9, 2, 6]) == [1, 1, 2, 3, 4, 5, 6, 9]


class TestQuickSort:
    @pytest.mark.sorting
    @pytest.mark.divide_conquer
    @pytest.mark.medium
    def test_basic(self):
        assert quick_sort([5, 2, 8, 1, 9]) == [1, 2, 5, 8, 9]
    
    @pytest.mark.sorting
    @pytest.mark.divide_conquer
    @pytest.mark.medium
    def test_already_sorted(self):
        assert quick_sort([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]
    
    @pytest.mark.sorting
    @pytest.mark.divide_conquer
    @pytest.mark.medium
    def test_reverse_sorted(self):
        assert quick_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]
    
    @pytest.mark.sorting
    @pytest.mark.divide_conquer
    @pytest.mark.medium
    def test_duplicates(self):
        assert quick_sort([3, 1, 4, 1, 5, 9, 2, 6]) == [1, 1, 2, 3, 4, 5, 6, 9]
