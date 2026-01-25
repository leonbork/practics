"""Tests for Linked Lists problems."""

import os
import sys

import allure
import pytest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from data_structures import ListNode, create_linked_list, linked_list_to_list
from problems.linked_lists import has_cycle, merge_two_lists, reverse_linked_list


@allure.feature("Linked Lists")
@allure.story("Reverse Linked List")
class TestReverseLinkedList:
    @allure.title("Test reverse basic linked list")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.linked_list
    @pytest.mark.two_pointer
    @pytest.mark.easy
    def test_basic(self):
        """Verify reverse_linked_list correctly reverses a linked list."""
        head = create_linked_list([1, 2, 3, 4, 5])
        reversed_head = reverse_linked_list(head)
        assert linked_list_to_list(reversed_head) == [5, 4, 3, 2, 1]

    @allure.title("Test reverse single node")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.linked_list
    @pytest.mark.two_pointer
    @pytest.mark.easy
    def test_single_node(self):
        """Verify reverse_linked_list handles single node."""
        head = create_linked_list([1])
        reversed_head = reverse_linked_list(head)
        assert linked_list_to_list(reversed_head) == [1]

    @allure.title("Test reverse empty list")
    @allure.severity(allure.severity_level.MINOR)
    @pytest.mark.linked_list
    @pytest.mark.two_pointer
    @pytest.mark.easy
    def test_empty_list(self):
        """Verify reverse_linked_list handles empty list."""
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
