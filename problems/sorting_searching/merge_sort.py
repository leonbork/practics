"""Merge Sort problem implementation."""

from typing import List


def merge_sort(nums: List[int]) -> List[int]:
    """
    Sort an array using merge sort algorithm.
    
    Args:
        nums: List of integers to sort
        
    Returns:
        Sorted list
        
    Time Complexity: O(n log n)
    Space Complexity: O(n)
    
    Example:
        >>> merge_sort([5, 2, 8, 1, 9])
        [1, 2, 5, 8, 9]
    """
    if len(nums) <= 1:
        return nums
    
    mid = len(nums) // 2
    left = merge_sort(nums[:mid])
    right = merge_sort(nums[mid:])
    
    return merge(left, right)


def merge(left: List[int], right: List[int]) -> List[int]:
    """Helper function to merge two sorted arrays."""
    result = []
    i = j = 0
    
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    
    result.extend(left[i:])
    result.extend(right[j:])
    
    return result
