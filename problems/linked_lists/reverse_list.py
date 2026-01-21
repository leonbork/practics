"""Reverse Linked List problem implementation."""

from typing import Optional
from data_structures.linked_list import ListNode


def reverse_linked_list(head: Optional[ListNode]) -> Optional[ListNode]:
    """
    Reverse a singly linked list.
    
    Args:
        head: Head of the linked list
        
    Returns:
        Head of the reversed linked list
        
    Time Complexity: O(n)
    Space Complexity: O(1)
    
    Example:
        >>> from data_structures import create_linked_list, linked_list_to_list
        >>> head = create_linked_list([1, 2, 3, 4, 5])
        >>> reversed_head = reverse_linked_list(head)
        >>> linked_list_to_list(reversed_head)
        [5, 4, 3, 2, 1]
    """
    prev = None
    current = head
    
    while current:
        next_node = current.next
        current.next = prev
        prev = current
        current = next_node
    
    return prev
