"""Binary Search problem implementation."""

from typing import List


def binary_search(nums: List[int], target: int) -> int:
    """
    Search for a target value in a sorted array.
    
    Args:
        nums: Sorted list of integers
        target: Target value to find
        
    Returns:
        Index of target, or -1 if not found
        
    Time Complexity: O(log n)
    Space Complexity: O(1)
    
    Example:
        >>> binary_search([1, 2, 3, 4, 5], 3)
        2
    """
    left, right = 0, len(nums) - 1
    
    while left <= right:
        mid = left + (right - left) // 2
        
        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    
    return -1
