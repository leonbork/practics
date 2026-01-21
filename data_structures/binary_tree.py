"""Binary Tree implementation for interview practice."""

class TreeNode:
    """Node in a binary tree."""
    
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
    
    def __repr__(self):
        return f"TreeNode({self.val})"


def create_binary_tree(values):
    """
    Create a binary tree from a list (level-order, None for missing nodes).
    
    Args:
        values: List of values in level-order (None for missing nodes)
        
    Returns:
        Root node of the binary tree
        
    Example:
        >>> root = create_binary_tree([1, 2, 3, None, None, 4, 5])
        Creates:
              1
             / \
            2   3
               / \
              4   5
    """
    if not values or values[0] is None:
        return None
    
    root = TreeNode(values[0])
    queue = [root]
    i = 1
    
    while queue and i < len(values):
        node = queue.pop(0)
        
        # Left child
        if i < len(values) and values[i] is not None:
            node.left = TreeNode(values[i])
            queue.append(node.left)
        i += 1
        
        # Right child
        if i < len(values) and values[i] is not None:
            node.right = TreeNode(values[i])
            queue.append(node.right)
        i += 1
    
    return root


def tree_to_list(root):
    """
    Convert a binary tree to a list (level-order).
    
    Args:
        root: Root node of the binary tree
        
    Returns:
        List of values in level-order
    """
    if not root:
        return []
    
    result = []
    queue = [root]
    
    while queue:
        node = queue.pop(0)
        
        if node:
            result.append(node.val)
            queue.append(node.left)
            queue.append(node.right)
        else:
            result.append(None)
    
    # Remove trailing None values
    while result and result[-1] is None:
        result.pop()
    
    return result
