"""Maximum Depth of Binary Tree problem implementation."""

from typing import Optional
from data_structures.binary_tree import TreeNode


def max_depth(root: Optional[TreeNode]) -> int:
    """
    Find the maximum depth of a binary tree.
    
    Args:
        root: Root of the binary tree
        
    Returns:
        Maximum depth of the tree
        
    Time Complexity: O(n)
    Space Complexity: O(h) where h is height
    
    Example:
        >>> from data_structures import create_binary_tree
        >>> root = create_binary_tree([3, 9, 20, None, None, 15, 7])
        >>> max_depth(root)
        3
    """
    if not root:
        return 0
    
    left_depth = max_depth(root.left)
    right_depth = max_depth(root.right)
    
    return max(left_depth, right_depth) + 1
