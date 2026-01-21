"""Longest Substring Without Repeating Characters problem implementation."""


def longest_substring_without_repeating(s: str) -> int:
    """
    Find the length of the longest substring without repeating characters.
    
    Args:
        s: Input string
        
    Returns:
        Length of longest substring without repeating characters
        
    Time Complexity: O(n)
    Space Complexity: O(min(n, m)) where m is charset size
    
    Example:
        >>> longest_substring_without_repeating("abcabcbb")
        3
    """
    char_index = {}
    max_length = 0
    start = 0
    
    for end, char in enumerate(s):
        if char in char_index and char_index[char] >= start:
            start = char_index[char] + 1
        
        char_index[char] = end
        max_length = max(max_length, end - start + 1)
    
    return max_length
