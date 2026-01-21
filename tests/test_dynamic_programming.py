"""Tests for Dynamic Programming problems."""

import pytest
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from problems.dynamic_programming import climb_stairs, rob, coin_change


class TestClimbStairs:
    @pytest.mark.dp
    @pytest.mark.easy
    def test_basic(self):
        assert climb_stairs(3) == 3
    
    @pytest.mark.dp
    @pytest.mark.easy
    def test_larger(self):
        assert climb_stairs(5) == 8
    
    @pytest.mark.dp
    @pytest.mark.easy
    def test_edge_cases(self):
        assert climb_stairs(1) == 1
        assert climb_stairs(2) == 2


class TestRob:
    @pytest.mark.dp
    @pytest.mark.medium
    def test_basic(self):
        assert rob([1, 2, 3, 1]) == 4
    
    @pytest.mark.dp
    @pytest.mark.medium
    def test_larger(self):
        assert rob([2, 7, 9, 3, 1]) == 12
    
    @pytest.mark.dp
    @pytest.mark.medium
    def test_edge_cases(self):
        assert rob([1]) == 1
        assert rob([]) == 0


class TestCoinChange:
    @pytest.mark.dp
    @pytest.mark.medium
    def test_basic(self):
        assert coin_change([1, 2, 5], 11) == 3
    
    @pytest.mark.dp
    @pytest.mark.medium
    def test_impossible(self):
        assert coin_change([2], 3) == -1
    
    @pytest.mark.dp
    @pytest.mark.medium
    def test_zero_amount(self):
        assert coin_change([1], 0) == 0
    
    @pytest.mark.dp
    @pytest.mark.medium
    def test_exact_match(self):
        assert coin_change([1, 2, 5], 5) == 1
