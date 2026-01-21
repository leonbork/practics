"""Product of Array Except Self problem implementation."""

from typing import List


def product_except_self(nums: List[int]) -> List[int]:
    """
    Calculate product of array except self without using division.
    
    Args:
        nums: List of integers
        
    Returns:
        List where each element is the product of all elements except itself
        
    Time Complexity: O(n)
    Space Complexity: O(1) - output array doesn't count
    
    Example:
        >>> product_except_self([1, 2, 3, 4])
        [24, 12, 8, 6]
    """
    n = len(nums)
    result = [1] * n
    
    # Calculate left products
    left_product = 1
    for i in range(n):
        result[i] = left_product
        left_product *= nums[i]
    
    # Calculate right products and multiply
    right_product = 1
    for i in range(n - 1, -1, -1):
        result[i] *= right_product
        right_product *= nums[i]
    
    return result
