"""Tests for Linked Lists problems."""

import pytest
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from data_structures import ListNode, create_linked_list, linked_list_to_list
from problems.linked_lists import reverse_linked_list, has_cycle, merge_two_lists


class TestReverseLinkedList:
    @pytest.mark.linked_list
    @pytest.mark.two_pointer
    @pytest.mark.easy
    def test_basic(self):
        head = create_linked_list([1, 2, 3, 4, 5])
        reversed_head = reverse_linked_list(head)
        assert linked_list_to_list(reversed_head) == [5, 4, 3, 2, 1]
    
    @pytest.mark.linked_list
    @pytest.mark.two_pointer
    @pytest.mark.easy
    def test_single_node(self):
        head = create_linked_list([1])
        reversed_head = reverse_linked_list(head)
        assert linked_list_to_list(reversed_head) == [1]
    
    @pytest.mark.linked_list
    @pytest.mark.two_pointer
    @pytest.mark.easy
    def test_empty_list(self):
        assert reverse_linked_list(None) is None


class TestHasCycle:
    @pytest.mark.linked_list
    @pytest.mark.two_pointer
    @pytest.mark.easy
    def test_no_cycle(self):
        head = create_linked_list([1, 2, 3, 4])
        assert has_cycle(head) is False
    
    @pytest.mark.linked_list
    @pytest.mark.two_pointer
    @pytest.mark.easy
    def test_with_cycle(self):
        head = ListNode(1)
        head.next = ListNode(2)
        head.next.next = ListNode(3)
        head.next.next.next = head.next  # Create cycle
        assert has_cycle(head) is True
    
    @pytest.mark.linked_list
    @pytest.mark.two_pointer
    @pytest.mark.easy
    def test_empty_list(self):
        assert has_cycle(None) is False


class TestMergeTwoLists:
    @pytest.mark.linked_list
    @pytest.mark.two_pointer
    @pytest.mark.easy
    def test_basic(self):
        l1 = create_linked_list([1, 2, 4])
        l2 = create_linked_list([1, 3, 4])
        merged = merge_two_lists(l1, l2)
        assert linked_list_to_list(merged) == [1, 1, 2, 3, 4, 4]
    
    @pytest.mark.linked_list
    @pytest.mark.two_pointer
    @pytest.mark.easy
    def test_one_empty(self):
        l1 = create_linked_list([1, 2, 3])
        l2 = None
        merged = merge_two_lists(l1, l2)
        assert linked_list_to_list(merged) == [1, 2, 3]
    
    @pytest.mark.linked_list
    @pytest.mark.two_pointer
    @pytest.mark.easy
    def test_both_empty(self):
        merged = merge_two_lists(None, None)
        assert merged is None
