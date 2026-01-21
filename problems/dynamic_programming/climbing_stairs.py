"""Climbing Stairs problem implementation."""


def climb_stairs(n: int) -> int:
    """
    Count the number of ways to climb n stairs (1 or 2 steps at a time).
    
    Args:
        n: Number of stairs
        
    Returns:
        Number of distinct ways to climb to the top
        
    Time Complexity: O(n)
    Space Complexity: O(1)
    
    Example:
        >>> climb_stairs(3)
        3
    """
    if n <= 2:
        return n
    
    prev2 = 1
    prev1 = 2
    
    for i in range(3, n + 1):
        current = prev1 + prev2
        prev2 = prev1
        prev1 = current
    
    return prev1
