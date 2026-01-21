"""Validate Binary Search Tree problem implementation."""

from typing import Optional
from data_structures.binary_tree import TreeNode


def is_valid_bst(root: Optional[TreeNode]) -> bool:
    """
    Validate if a binary tree is a valid binary search tree.
    
    Args:
        root: Root of the binary tree
        
    Returns:
        True if valid BST, False otherwise
        
    Time Complexity: O(n)
    Space Complexity: O(h) where h is height
    
    Example:
        >>> from data_structures import create_binary_tree
        >>> root = create_binary_tree([2, 1, 3])
        >>> is_valid_bst(root)
        True
    """
    def validate(node, min_val, max_val):
        if not node:
            return True
        
        if node.val <= min_val or node.val >= max_val:
            return False
        
        return (validate(node.left, min_val, node.val) and
                validate(node.right, node.val, max_val))
    
    return validate(root, float('-inf'), float('inf'))
