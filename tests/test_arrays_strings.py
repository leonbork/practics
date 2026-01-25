"""Tests for Arrays and Strings problems."""

import os
import sys

import allure
import pytest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from problems.arrays_strings import (
    is_anagram,
    longest_substring_without_repeating,
    product_except_self,
    two_sum,
)


@allure.feature("Arrays & Strings")
@allure.story("Two Sum Problem")
class TestTwoSum:
    @allure.title("Test two sum with basic input")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.arrays
    @pytest.mark.hash_map
    @pytest.mark.easy
    def test_basic(self):
        """Verify two_sum finds correct indices for target sum."""
        with allure.step("Prepare test data"):
            nums = [2, 7, 11, 15]
            target = 9

        with allure.step("Execute two_sum function"):
            result = two_sum(nums, target)

        with allure.step("Verify result"):
            assert result == [0, 1]

    @allure.title("Test two sum with no solution")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.arrays
    @pytest.mark.hash_map
    @pytest.mark.easy
    def test_no_solution(self):
        """Verify two_sum returns None when no solution exists."""
        assert two_sum([1, 2, 3], 10) is None

    @allure.title("Test two sum with duplicate values")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.arrays
    @pytest.mark.hash_map
    @pytest.mark.easy
    def test_duplicates(self):
        """Verify two_sum handles duplicate values correctly."""
        assert two_sum([3, 3], 6) == [0, 1]

    @allure.title("Test two sum with negative numbers")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.arrays
    @pytest.mark.hash_map
    @pytest.mark.easy
    def test_negative_numbers(self):
        """Verify two_sum works with negative numbers."""
        assert two_sum([-1, -2, -3, -4, -5], -8) == [2, 4]


@allure.feature("Arrays & Strings")
@allure.story("Valid Anagram")
class TestIsAnagram:
    @allure.title("Test valid anagram")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.strings
    @pytest.mark.hash_map
    @pytest.mark.easy
    def test_valid_anagram(self):
        """Verify is_anagram correctly identifies valid anagrams."""
        assert is_anagram("anagram", "nagaram") is True

    @allure.title("Test invalid anagram")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.strings
    @pytest.mark.hash_map
    @pytest.mark.easy
    def test_not_anagram(self):
        """Verify is_anagram correctly identifies non-anagrams."""
        assert is_anagram("rat", "car") is False

    @allure.title("Test strings with different lengths")
    @allure.severity(allure.severity_level.MINOR)
    @pytest.mark.strings
    @pytest.mark.hash_map
    @pytest.mark.easy
    def test_different_lengths(self):
        """Verify is_anagram handles different length strings."""
        assert is_anagram("a", "ab") is False

    @allure.title("Test empty strings")
    @allure.severity(allure.severity_level.TRIVIAL)
    @pytest.mark.strings
    @pytest.mark.hash_map
    @pytest.mark.easy
    def test_empty_strings(self):
        """Verify is_anagram handles empty strings."""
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
