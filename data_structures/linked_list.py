"""Custom Linked List implementation for interview practice."""

class ListNode:
    """Node in a singly linked list."""
    
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
    
    def __repr__(self):
        return f"ListNode({self.val})"


def create_linked_list(values):
    """
    Create a linked list from a list of values.
    
    Args:
        values: List of values to create nodes from
        
    Returns:
        Head node of the linked list
        
    Example:
        >>> head = create_linked_list([1, 2, 3])
        >>> print_linked_list(head)
        1 -> 2 -> 3 -> None
    """
    if not values:
        return None
    
    head = ListNode(values[0])
    current = head
    
    for val in values[1:]:
        current.next = ListNode(val)
        current = current.next
    
    return head


def linked_list_to_list(head):
    """
    Convert a linked list to a Python list.
    
    Args:
        head: Head node of the linked list
        
    Returns:
        List of values from the linked list
    """
    result = []
    current = head
    
    while current:
        result.append(current.val)
        current = current.next
    
    return result


def print_linked_list(head):
    """
    Print a linked list in readable format.
    
    Args:
        head: Head node of the linked list
    """
    values = linked_list_to_list(head)
    print(" -> ".join(map(str, values)) + " -> None")
