"""Tests for Trees and Graphs problems."""

import pytest
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from data_structures import TreeNode, create_binary_tree
from problems.trees_graphs import inorder_traversal, max_depth, is_valid_bst


class TestInorderTraversal:
    @pytest.mark.tree
    @pytest.mark.dfs
    @pytest.mark.easy
    def test_basic(self):
        root = create_binary_tree([1, None, 2, 3])
        assert inorder_traversal(root) == [1, 3, 2]
    
    @pytest.mark.tree
    @pytest.mark.dfs
    @pytest.mark.easy
    def test_empty_tree(self):
        assert inorder_traversal(None) == []
    
    @pytest.mark.tree
    @pytest.mark.dfs
    @pytest.mark.easy
    def test_single_node(self):
        root = TreeNode(1)
        assert inorder_traversal(root) == [1]


class TestMaxDepth:
    @pytest.mark.tree
    @pytest.mark.dfs
    @pytest.mark.easy
    def test_basic(self):
        root = create_binary_tree([3, 9, 20, None, None, 15, 7])
        assert max_depth(root) == 3
    
    @pytest.mark.tree
    @pytest.mark.dfs
    @pytest.mark.easy
    def test_single_node(self):
        root = TreeNode(1)
        assert max_depth(root) == 1
    
    @pytest.mark.tree
    @pytest.mark.dfs
    @pytest.mark.easy
    def test_empty_tree(self):
        assert max_depth(None) == 0


class TestIsValidBST:
    @pytest.mark.tree
    @pytest.mark.dfs
    @pytest.mark.medium
    def test_valid_bst(self):
        root = create_binary_tree([2, 1, 3])
        assert is_valid_bst(root) is True
    
    @pytest.mark.tree
    @pytest.mark.dfs
    @pytest.mark.medium
    def test_invalid_bst(self):
        root = create_binary_tree([5, 1, 4, None, None, 3, 6])
        assert is_valid_bst(root) is False
    
    @pytest.mark.tree
    @pytest.mark.dfs
    @pytest.mark.medium
    def test_empty_tree(self):
        assert is_valid_bst(None) is True
    
    @pytest.mark.tree
    @pytest.mark.dfs
    @pytest.mark.medium
    def test_single_node(self):
        root = TreeNode(1)
        assert is_valid_bst(root) is True
