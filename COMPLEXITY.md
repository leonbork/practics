# Time and Space Complexity Guide

A comprehensive guide to understanding the complexity analysis of all problems in this interview practice project.

## 📚 Table of Contents

1. [Complexity Basics](#complexity-basics)
2. [Arrays & Strings](#arrays--strings)
3. [Linked Lists](#linked-lists)
4. [Trees & Graphs](#trees--graphs)
5. [Dynamic Programming](#dynamic-programming)
6. [Sorting & Searching](#sorting--searching)
7. [Quick Reference Table](#quick-reference-table)

---

## Complexity Basics

### What is Big O Notation?

Big O notation describes how the runtime or space requirements grow as the input size increases.

**Common Complexities (from fastest to slowest):**
- `O(1)` - Constant time
- `O(log n)` - Logarithmic time
- `O(n)` - Linear time
- `O(n log n)` - Linearithmic time
- `O(n²)` - Quadratic time
- `O(2ⁿ)` - Exponential time

### Time vs Space Complexity

- **Time Complexity**: How long the algorithm takes to run
- **Space Complexity**: How much extra memory the algorithm uses

---

## Arrays & Strings

### Two Sum

**Problem**: Find two numbers that add up to a target.

**Time Complexity: O(n)**
- We iterate through the array once
- Hash map lookup is O(1)
- Total: n iterations × O(1) lookup = O(n)

**Space Complexity: O(n)**
- We store up to n elements in the hash map
- Worst case: all elements stored before finding the answer

**Why not O(n²)?**
- Brute force (nested loops) would be O(n²)
- Hash map optimization reduces inner loop to O(1)

```python
# O(n²) brute force
for i in range(len(nums)):
    for j in range(i+1, len(nums)):  # Nested loop!
        if nums[i] + nums[j] == target:
            return [i, j]

# O(n) optimized
seen = {}
for i, num in enumerate(nums):  # Single loop
    if target - num in seen:     # O(1) lookup
        return [seen[target - num], i]
    seen[num] = i
```

---

### Valid Anagram

**Problem**: Check if two strings are anagrams.

**Time Complexity: O(n)**
- First loop through string s: O(n)
- Second loop through string t: O(n)
- Total: O(n) + O(n) = O(2n) = O(n)

**Space Complexity: O(1)**
- Hash map stores at most 26 characters (for lowercase English letters)
- Constant space regardless of input size
- If considering all Unicode: O(k) where k is charset size

**Alternative: Sorting**
```python
# O(n log n) time, O(1) space (if sorting in-place)
return sorted(s) == sorted(t)
```

---

### Longest Substring Without Repeating Characters

**Problem**: Find length of longest substring without repeating characters.

**Time Complexity: O(n)**
- Sliding window technique
- Each character visited at most twice (once by end, once by start)
- Total: O(2n) = O(n)

**Space Complexity: O(min(n, m))**
- n = length of string
- m = size of character set
- Hash map stores unique characters in current window
- At most min(n, m) characters stored

**How Sliding Window Works:**
```python
# Window expands with 'end', contracts with 'start'
# Example: "abcabcbb"
# Window: [a] -> [ab] -> [abc] -> [bc] -> [bca] -> [ca] -> [ab] -> [b] -> [bb] -> [b]
#         0-0    0-1     0-2      1-2     1-3      2-3     2-4     3-4    4-5     5-5
```

---

### Product of Array Except Self

**Problem**: Calculate product of all elements except current index.

**Time Complexity: O(n)**
- First pass (left products): O(n)
- Second pass (right products): O(n)
- Total: O(2n) = O(n)

**Space Complexity: O(1)**
- Output array doesn't count toward space complexity
- Only using two variables: `left_product` and `right_product`

**Why Two Passes?**
```python
# nums = [1, 2, 3, 4]
# Pass 1 (left products):  result = [1, 1, 2, 6]
# Pass 2 (right products): result = [24, 12, 8, 6]
```

---

## Linked Lists

### Reverse Linked List

**Problem**: Reverse a singly linked list.

**Time Complexity: O(n)**
- Visit each node exactly once
- n nodes → n operations

**Space Complexity: O(1)**
- Only using 3 pointers: `prev`, `current`, `next_node`
- No recursion, no extra data structures

**Iterative vs Recursive:**
```python
# Iterative: O(1) space
def reverse_iterative(head):
    prev = None
    while head:
        next_node = head.next
        head.next = prev
        prev = head
        head = next_node
    return prev

# Recursive: O(n) space (call stack)
def reverse_recursive(head):
    if not head or not head.next:
        return head
    new_head = reverse_recursive(head.next)
    head.next.next = head
    head.next = None
    return new_head
```

---

### Detect Cycle (Floyd's Algorithm)

**Problem**: Detect if linked list has a cycle.

**Time Complexity: O(n)**
- Fast pointer moves 2 steps, slow moves 1 step
- If cycle exists, they meet within n steps
- If no cycle, fast reaches end in n/2 steps

**Space Complexity: O(1)**
- Only two pointers: `slow` and `fast`

**Why It Works:**
- In a cycle, fast pointer gains 1 step on slow per iteration
- They will eventually meet (like runners on a track)

**Alternative: Hash Set**
```python
# O(n) time, O(n) space
def has_cycle_hashset(head):
    seen = set()
    while head:
        if head in seen:
            return True
        seen.add(head)
        head = head.next
    return False
```

---

### Merge Two Sorted Lists

**Problem**: Merge two sorted linked lists.

**Time Complexity: O(n + m)**
- n = length of list 1
- m = length of list 2
- Visit each node in both lists exactly once

**Space Complexity: O(1)**
- Only using pointers, no new nodes created
- Rearranging existing nodes

---

## Trees & Graphs

### Inorder Traversal

**Problem**: Traverse binary tree in-order (left, root, right).

**Time Complexity: O(n)**
- Visit each node exactly once
- n nodes → n operations

**Space Complexity: O(h)**
- h = height of tree
- Recursion call stack depth = height
- Best case (balanced): O(log n)
- Worst case (skewed): O(n)

**Traversal Orders:**
```python
# Inorder: Left -> Root -> Right
# Preorder: Root -> Left -> Right
# Postorder: Left -> Right -> Root
```

---

### Maximum Depth

**Problem**: Find maximum depth of binary tree.

**Time Complexity: O(n)**
- Must visit all nodes to find maximum
- Can't skip any subtree

**Space Complexity: O(h)**
- Recursion call stack
- Balanced tree: O(log n)
- Skewed tree: O(n)

**Iterative Alternative:**
```python
# BFS with queue: O(n) time, O(w) space
# w = maximum width of tree
from collections import deque

def max_depth_iterative(root):
    if not root:
        return 0
    queue = deque([(root, 1)])
    max_depth = 0
    while queue:
        node, depth = queue.popleft()
        max_depth = max(max_depth, depth)
        if node.left:
            queue.append((node.left, depth + 1))
        if node.right:
            queue.append((node.right, depth + 1))
    return max_depth
```

---

### Validate BST

**Problem**: Check if binary tree is a valid BST.

**Time Complexity: O(n)**
- Must check all nodes
- Each node validated once

**Space Complexity: O(h)**
- Recursion call stack
- Balanced: O(log n)
- Skewed: O(n)

**Key Insight:**
- Not enough to check `left.val < node.val < right.val`
- Must ensure ALL left subtree values < node < ALL right subtree values
- Use min/max bounds passed down recursively

---

## Dynamic Programming

### Climbing Stairs

**Problem**: Count ways to climb n stairs (1 or 2 steps at a time).

**Time Complexity: O(n)**
- Calculate each step from 3 to n once
- n iterations

**Space Complexity: O(1)**
- Only storing last two values
- Space-optimized from O(n) DP array

**Complexity Evolution:**
```python
# Recursive (exponential): O(2ⁿ) time, O(n) space
def climb_recursive(n):
    if n <= 2:
        return n
    return climb_recursive(n-1) + climb_recursive(n-2)

# DP with array: O(n) time, O(n) space
def climb_dp_array(n):
    dp = [0] * (n + 1)
    dp[1], dp[2] = 1, 2
    for i in range(3, n + 1):
        dp[i] = dp[i-1] + dp[i-2]
    return dp[n]

# Space-optimized: O(n) time, O(1) space
def climb_optimized(n):
    prev2, prev1 = 1, 2
    for i in range(3, n + 1):
        current = prev1 + prev2
        prev2, prev1 = prev1, current
    return prev1
```

---

### House Robber

**Problem**: Maximize money without robbing adjacent houses.

**Time Complexity: O(n)**
- Single pass through all houses
- Constant work per house

**Space Complexity: O(1)**
- Only two variables: `prev1` and `prev2`
- Space-optimized DP

**DP Recurrence:**
```
dp[i] = max(dp[i-1], dp[i-2] + nums[i])
       = max(don't rob house i, rob house i + best up to i-2)
```

---

### Coin Change

**Problem**: Find minimum coins to make amount.

**Time Complexity: O(amount × coins)**
- Outer loop: amount iterations (1 to amount)
- Inner loop: len(coins) iterations
- Total: amount × len(coins)

**Space Complexity: O(amount)**
- DP array of size (amount + 1)

**Why Not Greedy?**
```python
# Greedy fails: coins = [1, 3, 4], amount = 6
# Greedy: 4 + 1 + 1 = 3 coins
# Optimal: 3 + 3 = 2 coins

# DP builds up from smaller amounts
# dp[6] = min(dp[6-1]+1, dp[6-3]+1, dp[6-4]+1)
#       = min(dp[5]+1, dp[3]+1, dp[2]+1)
```

---

## Sorting & Searching

### Binary Search

**Problem**: Search in sorted array.

**Time Complexity: O(log n)**
- Each iteration halves the search space
- n → n/2 → n/4 → ... → 1
- Number of halvings = log₂(n)

**Space Complexity: O(1)**
- Iterative approach with two pointers
- No extra data structures

**Why Logarithmic?**
```
Array size: 1000
Iteration 1: 1000 → 500
Iteration 2: 500 → 250
Iteration 3: 250 → 125
...
Iteration 10: ~1

log₂(1000) ≈ 10 iterations
```

---

### Merge Sort

**Problem**: Sort an array using divide and conquer.

**Time Complexity: O(n log n)**
- Divide: log n levels (halving)
- Conquer: O(n) work per level (merging)
- Total: n × log n

**Space Complexity: O(n)**
- Temporary arrays for merging
- At each level, total space = O(n)

**Recursion Tree:**
```
Level 0: [8 elements]           - O(n) merge work
Level 1: [4] [4]                - O(n) merge work
Level 2: [2] [2] [2] [2]        - O(n) merge work
Level 3: [1] [1] [1] [1] ...    - O(n) merge work

Height = log n levels
Work per level = O(n)
Total = O(n log n)
```

---

### Quick Sort

**Problem**: Sort using pivot partitioning.

**Time Complexity:**
- **Average: O(n log n)**
- **Worst: O(n²)**

**Space Complexity: O(log n)**
- Recursion call stack
- Average depth = log n

**Why Worst Case O(n²)?**
```python
# Already sorted array with first element as pivot
[1, 2, 3, 4, 5]
# Partition 1: [] [1] [2,3,4,5]  - n comparisons
# Partition 2: [] [2] [3,4,5]    - n-1 comparisons
# ...
# Total: n + (n-1) + (n-2) + ... = n²/2 = O(n²)

# Randomized pivot or median-of-three helps avoid worst case
```

---

## Quick Reference Table

| Problem | Time | Space | Key Technique |
|---------|------|-------|---------------|
| **Arrays & Strings** |
| Two Sum | O(n) | O(n) | Hash map |
| Valid Anagram | O(n) | O(1) | Character counting |
| Longest Substring | O(n) | O(min(n,m)) | Sliding window |
| Product Except Self | O(n) | O(1) | Two passes |
| **Linked Lists** |
| Reverse List | O(n) | O(1) | Three pointers |
| Detect Cycle | O(n) | O(1) | Floyd's algorithm |
| Merge Two Lists | O(n+m) | O(1) | Two pointers |
| **Trees & Graphs** |
| Inorder Traversal | O(n) | O(h) | Recursion |
| Max Depth | O(n) | O(h) | Recursion |
| Validate BST | O(n) | O(h) | Min/max bounds |
| **Dynamic Programming** |
| Climbing Stairs | O(n) | O(1) | DP optimized |
| House Robber | O(n) | O(1) | DP optimized |
| Coin Change | O(amount×coins) | O(amount) | Bottom-up DP |
| **Sorting & Searching** |
| Binary Search | O(log n) | O(1) | Divide and conquer |
| Merge Sort | O(n log n) | O(n) | Divide and conquer |
| Quick Sort | O(n log n) avg | O(log n) | Partitioning |

**Legend:**
- n = input size (array length, string length, number of nodes)
- m = secondary input size (charset size, second list length)
- h = tree height (log n for balanced, n for skewed)

---

## 💡 Tips for Analyzing Complexity

1. **Count the loops**: Nested loops often indicate O(n²)
2. **Halving the input**: Usually O(log n)
3. **Recursion depth**: Contributes to space complexity
4. **Hash maps/sets**: O(1) average lookup time
5. **Sorting**: Usually O(n log n) for comparison-based sorts
6. **Tree height**: Balanced = O(log n), skewed = O(n)

---

## 🎯 Common Patterns

- **O(1)**: Direct access, math formula
- **O(log n)**: Binary search, balanced tree operations
- **O(n)**: Single pass, linear scan
- **O(n log n)**: Efficient sorting, divide and conquer
- **O(n²)**: Nested loops, brute force
- **O(2ⁿ)**: Recursive branching (Fibonacci without memoization)

Happy learning! 🚀
