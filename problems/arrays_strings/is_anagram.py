"""Valid Anagram problem implementation."""


def is_anagram(s: str, t: str) -> bool:
    """
    Check if two strings are anagrams.
    
    Args:
        s: First string
        t: Second string
        
    Returns:
        True if strings are anagrams, False otherwise
        
    Time Complexity: O(n)
    Space Complexity: O(1) - at most 26 characters
    
    Example:
        >>> is_anagram("anagram", "nagaram")
        True
    """
    if len(s) != len(t):
        return False
    
    char_count = {}
    
    for char in s:
        char_count[char] = char_count.get(char, 0) + 1
    
    for char in t:
        if char not in char_count:
            return False
        char_count[char] -= 1
        if char_count[char] < 0:
            return False
    
    return True
