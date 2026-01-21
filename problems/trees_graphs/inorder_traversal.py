"""Inorder Traversal problem implementation."""

from typing import Optional, List
from data_structures.binary_tree import TreeNode


def inorder_traversal(root: Optional[TreeNode]) -> List[int]:
    """
    Perform inorder traversal of a binary tree.
    
    Args:
        root: Root of the binary tree
        
    Returns:
        List of values in inorder sequence
        
    Time Complexity: O(n)
    Space Complexity: O(h) where h is height
    
    Example:
        >>> from data_structures import create_binary_tree
        >>> root = create_binary_tree([1, None, 2, 3])
        >>> inorder_traversal(root)
        [1, 3, 2]
    """
    result = []
    
    def traverse(node):
        if not node:
            return
        traverse(node.left)
        result.append(node.val)
        traverse(node.right)
    
    traverse(root)
    return result
