"""House Robber problem implementation."""

from typing import List


def rob(nums: List[int]) -> int:
    """
    House Robber: Maximize money without robbing adjacent houses.
    
    Args:
        nums: List of money in each house
        
    Returns:
        Maximum amount that can be robbed
        
    Time Complexity: O(n)
    Space Complexity: O(1)
    
    Example:
        >>> rob([1, 2, 3, 1])
        4
    """
    if not nums:
        return 0
    if len(nums) == 1:
        return nums[0]
    
    prev2 = 0
    prev1 = 0
    
    for num in nums:
        current = max(prev1, prev2 + num)
        prev2 = prev1
        prev1 = current
    
    return prev1
