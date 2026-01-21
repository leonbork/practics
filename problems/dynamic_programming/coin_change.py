"""Coin Change problem implementation."""

from typing import List


def coin_change(coins: List[int], amount: int) -> int:
    """
    Find minimum number of coins needed to make up the amount.
    
    Args:
        coins: List of coin denominations
        amount: Target amount
        
    Returns:
        Minimum number of coins, or -1 if impossible
        
    Time Complexity: O(amount * len(coins))
    Space Complexity: O(amount)
    
    Example:
        >>> coin_change([1, 2, 5], 11)
        3
    """
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0
    
    for i in range(1, amount + 1):
        for coin in coins:
            if coin <= i:
                dp[i] = min(dp[i], dp[i - coin] + 1)
    
    return dp[amount] if dp[amount] != float('inf') else -1
