"""Detect Cycle in Linked List problem implementation."""

from typing import Optional
from data_structures.linked_list import ListNode


def has_cycle(head: Optional[ListNode]) -> bool:
    """
    Detect if a linked list has a cycle.
    
    Args:
        head: Head of the linked list
        
    Returns:
        True if cycle exists, False otherwise
        
    Time Complexity: O(n)
    Space Complexity: O(1)
    
    Example:
        >>> head = ListNode(1)
        >>> head.next = ListNode(2)
        >>> head.next.next = head  # Create cycle
        >>> has_cycle(head)
        True
    """
    if not head or not head.next:
        return False
    
    slow = head
    fast = head.next
    
    while slow != fast:
        if not fast or not fast.next:
            return False
        slow = slow.next
        fast = fast.next.next
    
    return True
