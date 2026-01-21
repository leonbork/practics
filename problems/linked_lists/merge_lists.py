"""Merge Two Sorted Lists problem implementation."""

from typing import Optional
from data_structures.linked_list import ListNode


def merge_two_lists(l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
    """
    Merge two sorted linked lists.
    
    Args:
        l1: Head of first sorted linked list
        l2: Head of second sorted linked list
        
    Returns:
        Head of merged sorted linked list
        
    Time Complexity: O(n + m)
    Space Complexity: O(1)
    
    Example:
        >>> from data_structures import create_linked_list, linked_list_to_list
        >>> l1 = create_linked_list([1, 2, 4])
        >>> l2 = create_linked_list([1, 3, 4])
        >>> merged = merge_two_lists(l1, l2)
        >>> linked_list_to_list(merged)
        [1, 1, 2, 3, 4, 4]
    """
    dummy = ListNode(0)
    current = dummy
    
    while l1 and l2:
        if l1.val <= l2.val:
            current.next = l1
            l1 = l1.next
        else:
            current.next = l2
            l2 = l2.next
        current = current.next
    
    # Attach remaining nodes
    current.next = l1 if l1 else l2
    
    return dummy.next
