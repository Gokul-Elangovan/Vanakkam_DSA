# Vanakkam DSA

Structured Python solutions, complexity analysis, and pattern-based revision notes for Data Structures & Algorithms interview preparation.

**Total Problems:** 24 ÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂ· **Primary Language:** Python

---

## Quick Navigation

- [1. Two Pointers (9)](#1-two-pointers)
- [2. Binary Search (9)](#2-binary-search)
- [3. Sliding Window (3)](#3-sliding-window)
- [4. Hash Map & Frequency Counting (2)](#4-hash-map--frequency-counting)
- [5. Sorting & Array Manipulation (1)](#5-sorting--array-manipulation)

---

## 1. Two Pointers

| # | Problem | LeetCode Topics | Time | Space | Revision Note |
|---|---|---|---|---|---|
| 0011 | [Container With Most Water](./0011-container-with-most-water/) | `Array`, `Two Pointers`, `Greedy` | `O(n)` | `O(1)` | Shrink from the shorter wall inward to maximize width ÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂ min-height. |
| 0015 | [3Sum](./0015-3sum/) | `Array`, `Two Pointers`, `Sorting` | `O(nÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂ²)` | `O(1)` | Sort, fix `i`, run 2-pointer pair sum while skipping duplicates. |
| 0018 | [4Sum](./0018-4sum/) | `Array`, `Two Pointers`, `Sorting` | `O(nÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂ³)` | `O(1)` | Sort, fix `i` and `j`, run 2-pointer pair sum with duplicate skipping. |
| 0026 | [Remove Duplicates from Sorted Array](./0026-remove-duplicates-from-sorted-array/) | `Array`, `Two Pointers` | `O(n)` | `O(1)` | Slow-fast pointers overwrite unique elements in place. |
| 0042 | [Trapping Rain Water](./0042-trapping-rain-water/) | `Array`, `Two Pointers`, `Stack`, `DP` | `O(n)` | `O(1)` | Track `left_max` and `right_max`; advance the smaller boundary. |
| 0075 | [Sort Colors](./0075-sort-colors/) | `Array`, `Two Pointers`, `Sorting` | `O(n)` | `O(1)` | Dutch National Flag 3-way partitioning (`low`, `mid`, `high`). |
| 0189 | [Rotate Array](./0189-rotate-array/) | `Array`, `Math`, `Two Pointers` | `O(n)` | `O(1)` | Three-step in-place reversal: full array, first `k`, remaining `n-k`. |
| 0283 | [Move Zeroes](./0283-move-zeroes/) | `Array`, `Two Pointers` | `O(n)` | `O(1)` | Partition non-zeroes forward while preserving relative order. |
| 0977 | [Squares of a Sorted Array](./0977-squares-of-a-sorted-array/) | `Array`, `Two Pointers`, `Sorting` | `O(n)` | `O(n)` | Compare absolute values at both ends and fill result from back. |

---

## 2. Binary Search

| # | Problem | LeetCode Topics | Time | Space | Revision Note |
|---|---|---|---|---|---|
| 0033 | [Search in Rotated Sorted Array](./0033-search-in-rotated-sorted-array/) | `Array`, `Binary Search` | `O(log n)` | `O(1)` | Identify which half is sorted, then check if `target` lies inside it. |
| 0034 | [Find First and Last Position](./0034-find-first-and-last-position-of-element-in-sorted-array/) | `Array`, `Binary Search` | `O(log n)` | `O(1)` | Run two biased binary searches: left-bound and right-bound. |
| 0035 | [Search Insert Position](./0035-search-insert-position/) | `Array`, `Binary Search` | `O(log n)` | `O(1)` | Classic lower-bound search; `left` lands on the insertion index. |
| 0069 | [Sqrt(x)](./0069-sqrtx/) | `Math`, `Binary Search` | `O(log x)` | `O(1)` | Binary search on answer space `[0, x]` for largest `midÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂ² <= x`. |
| 0074 | [Search a 2D Matrix](./0074-search-a-2d-matrix/) | `Array`, `Binary Search`, `Matrix` | `O(log(mÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂ·n))` | `O(1)` | Map 1D index `mid` to 2D `(mid // cols, mid % cols)`. |
| 0153 | [Find Minimum in Rotated Sorted Array](./0153-find-minimum-in-rotated-sorted-array/) | `Array`, `Binary Search` | `O(log n)` | `O(1)` | Compare `nums[mid]` with `nums[right]` to discard the sorted half. |
| 0162 | [Find Peak Element](./0162-find-peak-element/) | `Array`, `Binary Search` | `O(log n)` | `O(1)` | Follow the ascending slope (`nums[mid] < nums[mid+1]` -> `left = mid + 1`). |
| 0278 | [First Bad Version](./0278-first-bad-version/) | `Binary Search`, `Interactive` | `O(log n)` | `O(1)` | Lower-bound binary search on monotonic `isBadVersion` predicate. |
| 0704 | [Binary Search](./0704-binary-search/) | `Array`, `Binary Search` | `O(log n)` | `O(1)` | Standard inclusive `[left, right]` interval search. |

---

## 3. Sliding Window

| # | Problem | LeetCode Topics | Time | Space | Revision Note |
|---|---|---|---|---|---|
| 0209 | [Minimum Size Subarray Sum](./0209-minimum-size-subarray-sum/) | `Array`, `Sliding Window`, `Prefix Sum`, `Binary Search` | `O(n)` | `O(1)` | Expand `right` to reach `>= target`, then shrink `left` greedily. |
| 0643 | [Maximum Average Subarray I](./0643-maximum-average-subarray-i/) | `Array`, `Sliding Window` | `O(n)` | `O(1)` | Fixed-size window of length `k`; slide by adding incoming and dropping outgoing. |
| 0904 | [Fruit Into Baskets](./0904-fruit-into-baskets/) | `Array`, `Hash Table`, `Sliding Window` | `O(n)` | `O(1)` | Longest subarray with at most 2 distinct fruit types using a frequency map. |

---

## 4. Hash Map & Frequency Counting

| # | Problem | LeetCode Topics | Time | Space | Revision Note |
|---|---|---|---|---|---|
| 0001 | [Two Sum](./0001-two-sum/) | `Array`, `Hash Table` | `O(n)` | `O(n)` | Single-pass complement lookup (`target - num`) in a hash map. |
| ÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂ¢ÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂ | [Count Frequency](./count-frequency/) | `String`, `Hash Table` | `O(n)` | `O(k)` | Fundamental dictionary frequency counting pattern. |

---

## 5. Sorting & Array Manipulation

| # | Problem | LeetCode Topics | Time | Space | Revision Note |
|---|---|---|---|---|---|
| 0912 | [Sort an Array](./0912-sort-an-array/) | `Array`, `Divide and Conquer`, `Sorting` | `O(n log n)` | `O(n)` | Divide-and-conquer sorting without built-in `sort()`. |

---

## Repository Structure

Each problem folder contains:
- `<problem-slug>.py` ÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂ¢ÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂ Clean Python solution with time/space complexity and revision notes.
- `README.md` ÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂ¢ÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂÃÂ Problem description, examples, and constraints.

<!---LeetCode Topics Start-->
# LeetCode Topics
## Array
|  |
| ------- |
| [0001-two-sum](https://github.com/Gokul-Elangovan/Maang_Focus/tree/master/0001-two-sum) |
| [0034-find-first-and-last-position-of-element-in-sorted-array](https://github.com/Gokul-Elangovan/Maang_Focus/tree/master/0034-find-first-and-last-position-of-element-in-sorted-array) |
| [2058-concatenation-of-array](https://github.com/Gokul-Elangovan/Maang_Focus/tree/master/2058-concatenation-of-array) |
## Binary Search
|  |
| ------- |
| [0034-find-first-and-last-position-of-element-in-sorted-array](https://github.com/Gokul-Elangovan/Maang_Focus/tree/master/0034-find-first-and-last-position-of-element-in-sorted-array) |
| [0367-valid-perfect-square](https://github.com/Gokul-Elangovan/Maang_Focus/tree/master/0367-valid-perfect-square) |
| [0374-guess-number-higher-or-lower](https://github.com/Gokul-Elangovan/Maang_Focus/tree/master/0374-guess-number-higher-or-lower) |
## Simulation
|  |
| ------- |
| [0258-add-digits](https://github.com/Gokul-Elangovan/Maang_Focus/tree/master/0258-add-digits) |
| [2058-concatenation-of-array](https://github.com/Gokul-Elangovan/Maang_Focus/tree/master/2058-concatenation-of-array) |
## Math
|  |
| ------- |
| [0258-add-digits](https://github.com/Gokul-Elangovan/Maang_Focus/tree/master/0258-add-digits) |
| [0367-valid-perfect-square](https://github.com/Gokul-Elangovan/Maang_Focus/tree/master/0367-valid-perfect-square) |
## Interactive
|  |
| ------- |
| [0374-guess-number-higher-or-lower](https://github.com/Gokul-Elangovan/Maang_Focus/tree/master/0374-guess-number-higher-or-lower) |
## Hash Table
|  |
| ------- |
| [0001-two-sum](https://github.com/Gokul-Elangovan/Maang_Focus/tree/master/0001-two-sum) |
## Number Theory
|  |
| ------- |
| [0258-add-digits](https://github.com/Gokul-Elangovan/Maang_Focus/tree/master/0258-add-digits) |
<!---LeetCode Topics End-->