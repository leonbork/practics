"""Quick Sort problem implementation."""

from typing import List


def quick_sort(nums: List[int]) -> List[int]:
    """
    Sort an array using quick sort algorithm.
    
    Args:
        nums: List of integers to sort
        
    Returns:
        Sorted list
        
    Time Complexity: O(n log n) average, O(n²) worst
    Space Complexity: O(log n)
    
    Example:
        >>> quick_sort([5, 2, 8, 1, 9])
        [1, 2, 5, 8, 9]
    """
    if len(nums) <= 1:
        return nums
    
    pivot = nums[len(nums) // 2]
    left = [x for x in nums if x < pivot]
    middle = [x for x in nums if x == pivot]
    right = [x for x in nums if x > pivot]
    
    return quick_sort(left) + middle + quick_sort(right)
