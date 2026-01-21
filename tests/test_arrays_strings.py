"""Tests for Arrays and Strings problems."""

import pytest
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from problems.arrays_strings import (
    two_sum,
    is_anagram,
    longest_substring_without_repeating,
    product_except_self
)


class TestTwoSum:
    @pytest.mark.arrays
    @pytest.mark.hash_map
    @pytest.mark.easy
    def test_basic(self):
        assert two_sum([2, 7, 11, 15], 9) == [0, 1]
    
    @pytest.mark.arrays
    @pytest.mark.hash_map
    @pytest.mark.easy
    def test_no_solution(self):
        assert two_sum([1, 2, 3], 10) is None
    
    @pytest.mark.arrays
    @pytest.mark.hash_map
    @pytest.mark.easy
    def test_duplicates(self):
        assert two_sum([3, 3], 6) == [0, 1]
    
    @pytest.mark.arrays
    @pytest.mark.hash_map
    @pytest.mark.easy
    def test_negative_numbers(self):
        assert two_sum([-1, -2, -3, -4, -5], -8) == [2, 4]


class TestIsAnagram:
    @pytest.mark.strings
    @pytest.mark.hash_map
    @pytest.mark.easy
    def test_valid_anagram(self):
        assert is_anagram("anagram", "nagaram") is True
    
    @pytest.mark.strings
    @pytest.mark.hash_map
    @pytest.mark.easy
    def test_not_anagram(self):
        assert is_anagram("rat", "car") is False
    
    @pytest.mark.strings
    @pytest.mark.hash_map
    @pytest.mark.easy
    def test_different_lengths(self):
        assert is_anagram("a", "ab") is False
    
    @pytest.mark.strings
    @pytest.mark.hash_map
    @pytest.mark.easy
    def test_empty_strings(self):
        assert is_anagram("", "") is True


class TestLongestSubstring:
    @pytest.mark.strings
    @pytest.mark.sliding_window
    @pytest.mark.medium
    def test_repeating_chars(self):
        assert longest_substring_without_repeating("abcabcbb") == 3
    
    @pytest.mark.strings
    @pytest.mark.sliding_window
    @pytest.mark.medium
    def test_all_same(self):
        assert longest_substring_without_repeating("bbbbb") == 1
    
    @pytest.mark.strings
    @pytest.mark.sliding_window
    @pytest.mark.medium
    def test_no_repeating(self):
        assert longest_substring_without_repeating("pwwkew") == 3
    
    @pytest.mark.strings
    @pytest.mark.sliding_window
    @pytest.mark.medium
    def test_empty_string(self):
        assert longest_substring_without_repeating("") == 0


class TestProductExceptSelf:
    @pytest.mark.arrays
    @pytest.mark.medium
    def test_basic(self):
        assert product_except_self([1, 2, 3, 4]) == [24, 12, 8, 6]
    
    @pytest.mark.arrays
    @pytest.mark.medium
    def test_with_zero(self):
        assert product_except_self([0, 1, 2, 3]) == [6, 0, 0, 0]
    
    @pytest.mark.arrays
    @pytest.mark.medium
    def test_negative_numbers(self):
        assert product_except_self([-1, 1, 0, -3, 3]) == [0, 0, 9, 0, 0]
