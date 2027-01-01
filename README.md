# Vanakkam DSA

Categorized tracker of solved LeetCode problems and practice scripts in this repository. Each problem folder contains the problem statement (`README.md`) and the Python solution with revision notes.

> **Repository Status:** **54** LeetCode problem folders (**53 solved** matching LeetCode profile `Gokul_Elangovan` + 1 incomplete stub: `0912-sort-an-array`, not yet submitted on LeetCode) and 2 local practice scripts in `Practice_codes/`. *(1 problem currently attempting on LeetCode: `#415 Add Strings`.)*
>
> **Solved Breakdown (LeetCode):** **33 Easy** · **19 Medium** · **1 Hard** *(Total Solved: 53)*
>
> **Folder Breakdown:** **33 Easy** · **20 Medium** · **1 Hard** *(Total Folders: 54)*

## Category Summary

| Category | Count |
| --- | :---: |
| [Two Pointers](#two-pointers) | 13 |
| [Sliding Window](#sliding-window) | 3 |
| [Binary Search](#binary-search) | 11 |
| [Stack](#stack) | 8 |
| [Hashing](#hashing) | 8 |
| [Arrays](#arrays) | 6 |
| [Strings](#strings) | 2 |
| [Math & Random](#math--random) | 3 |
| [Practice](#practice) | 2 scripts |

---

## Two Pointers

| Folder | Problem | Difficulty | Pattern Used | Solution |
| --- | --- | :---: | --- | :---: |
| [0001-two-sum](./0001-two-sum) | 1. Two Sum | Easy | Sorting + Two Pointers | [Python](./0001-two-sum/0001-two-sum.py) |
| [0011-container-with-most-water](./0011-container-with-most-water) | 11. Container With Most Water | Medium | Opposite Direction (Greedy) | [Python](./0011-container-with-most-water/0011-container-with-most-water.py) |
| [0015-3sum](./0015-3sum) | 15. 3Sum | Medium | Sorting + Fixed Anchor + Two Pointers | [Python](./0015-3sum/0015-3sum.py) |
| [0018-4sum](./0018-4sum) | 18. 4Sum | Medium | Sorting + Nested Anchors + Two Pointers | [Python](./0018-4sum/0018-4sum.py) |
| [0026-remove-duplicates-from-sorted-array](./0026-remove-duplicates-from-sorted-array) | 26. Remove Duplicates from Sorted Array | Easy | Same Direction / In-Place Filtering | [Python](./0026-remove-duplicates-from-sorted-array/0026-remove-duplicates-from-sorted-array.py) |
| [0027-remove-element](./0027-remove-element) | 27. Remove Element | Easy | Same Direction / In-Place Filtering | [Python](./0027-remove-element/0027-remove-element.py) |
| [0042-trapping-rain-water](./0042-trapping-rain-water) | 42. Trapping Rain Water | Hard | Two Pointers + Running Max | [Python](./0042-trapping-rain-water/0042-trapping-rain-water.py) |
| [0075-sort-colors](./0075-sort-colors) | 75. Sort Colors | Medium | Three Pointers (Dutch National Flag) | [Python](./0075-sort-colors/0075-sort-colors.py) |
| [0125-valid-palindrome](./0125-valid-palindrome) | 125. Valid Palindrome | Easy | Opposite Direction (Alphanumeric Filtering) | [Python](./0125-valid-palindrome/0125-valid-palindrome.py) |
| [0167-two-sum-ii-input-array-is-sorted](./0167-two-sum-ii-input-array-is-sorted) | 167. Two Sum II - Input Array Is Sorted | Medium | Opposite Direction (Sorted Array) | [Python](./0167-two-sum-ii-input-array-is-sorted/0167-two-sum-ii-input-array-is-sorted.py) |
| [0283-move-zeroes](./0283-move-zeroes) | 283. Move Zeroes | Easy | Same Direction | [Python](./0283-move-zeroes/0283-move-zeroes.py) |
| [0344-reverse-string](./0344-reverse-string) | 344. Reverse String | Easy | Opposite Direction (In-Place Swap) | [Python](./0344-reverse-string/0344-reverse-string.py) |
| [0977-squares-of-a-sorted-array](./0977-squares-of-a-sorted-array) | 977. Squares of a Sorted Array | Easy | Opposite Direction | [Python](./0977-squares-of-a-sorted-array/0977-squares-of-a-sorted-array.py) |

*Also uses Two Pointers:* [4264-first-matching-character-from-both-ends](./4264-first-matching-character-from-both-ends) (listed under [Strings](#strings)).

---

## Sliding Window

| Folder | Problem | Difficulty | Pattern Used | Solution |
| --- | --- | :---: | --- | :---: |
| [0209-minimum-size-subarray-sum](./0209-minimum-size-subarray-sum) | 209. Minimum Size Subarray Sum | Medium | Variable-Size Sliding Window | [Python](./0209-minimum-size-subarray-sum/0209-minimum-size-subarray-sum.py) |
| [0643-maximum-average-subarray-i](./0643-maximum-average-subarray-i) | 643. Maximum Average Subarray I | Easy | Fixed-Size Sliding Window | [Python](./0643-maximum-average-subarray-i/0643-maximum-average-subarray-i.py) |
| [0904-fruit-into-baskets](./0904-fruit-into-baskets) | 904. Fruit Into Baskets | Medium | Variable-Size Sliding Window + Hash Map | [Python](./0904-fruit-into-baskets/0904-fruit-into-baskets.py) |

---

## Binary Search

| Folder | Problem | Difficulty | Pattern Used | Solution |
| --- | --- | :---: | --- | :---: |
| [0033-search-in-rotated-sorted-array](./0033-search-in-rotated-sorted-array) | 33. Search in Rotated Sorted Array | Medium | Modified Binary Search (Rotated) | [Python](./0033-search-in-rotated-sorted-array/0033-search-in-rotated-sorted-array.py) |
| [0034-find-first-and-last-position-of-element-in-sorted-array](./0034-find-first-and-last-position-of-element-in-sorted-array) | 34. Find First and Last Position of Element in Sorted Array | Medium | Two Binary Searches | [Python](./0034-find-first-and-last-position-of-element-in-sorted-array/0034-find-first-and-last-position-of-element-in-sorted-array.py) |
| [0035-search-insert-position](./0035-search-insert-position) | 35. Search Insert Position | Easy | Binary Search (Lower Bound) | [Python](./0035-search-insert-position/0035-search-insert-position.py) |
| [0069-sqrtx](./0069-sqrtx) | 69. Sqrt(x) | Easy | Binary Search on Answer | [Python](./0069-sqrtx/0069-sqrtx.py) |
| [0074-search-a-2d-matrix](./0074-search-a-2d-matrix) | 74. Search a 2D Matrix | Medium | Binary Search on Virtual 1D Matrix | [Python](./0074-search-a-2d-matrix/0074-search-a-2d-matrix.py) |
| [0153-find-minimum-in-rotated-sorted-array](./0153-find-minimum-in-rotated-sorted-array) | 153. Find Minimum in Rotated Sorted Array | Medium | Modified Binary Search (Rotated) | [Python](./0153-find-minimum-in-rotated-sorted-array/0153-find-minimum-in-rotated-sorted-array.py) |
| [0162-find-peak-element](./0162-find-peak-element) | 162. Find Peak Element | Medium | Binary Search | [Python](./0162-find-peak-element/0162-find-peak-element.py) |
| [0278-first-bad-version](./0278-first-bad-version) | 278. First Bad Version | Easy | Binary Search on Monotonic Predicate | [Python](./0278-first-bad-version/0278-first-bad-version.py) |
| [0367-valid-perfect-square](./0367-valid-perfect-square) | 367. Valid Perfect Square | Easy | Binary Search on Answer | [Python](./0367-valid-perfect-square/0367-valid-perfect-square.py) |
| [0374-guess-number-higher-or-lower](./0374-guess-number-higher-or-lower) | 374. Guess Number Higher or Lower | Easy | Binary Search on Answer | [Python](./0374-guess-number-higher-or-lower/0374-guess-number-higher-or-lower.py) |
| [0704-binary-search](./0704-binary-search) | 704. Binary Search | Easy | Standard Binary Search | [Python](./0704-binary-search/0704-binary-search.py) |

---

## Stack

| Folder | Problem | Difficulty | Pattern Used | Solution |
| --- | --- | :---: | --- | :---: |
| [0020-valid-parentheses](./0020-valid-parentheses) | 20. Valid Parentheses | Easy | Stack + Matching Brackets | [Python](./0020-valid-parentheses/0020-valid-parentheses.py) |
| [0150-evaluate-reverse-polish-notation](./0150-evaluate-reverse-polish-notation) | 150. Evaluate Reverse Polish Notation | Medium | Stack + RPN | [Python](./0150-evaluate-reverse-polish-notation/0150-evaluate-reverse-polish-notation.py) |
| [0155-min-stack](./0155-min-stack) | 155. Min Stack | Medium | Stack + Auxiliary Min Stack | [Python](./0155-min-stack/0155-min-stack.py) |
| [0394-decode-string](./0394-decode-string) | 394. Decode String | Medium | Stack + Nested Pattern Expansion | [Python](./0394-decode-string/0394-decode-string.py) |
| [0496-next-greater-element-i](./0496-next-greater-element-i) | 496. Next Greater Element I | Easy | Monotonic Decreasing Stack + Hash Map | [Python](./0496-next-greater-element-i/0496-next-greater-element-i.py) |
| [0682-baseball-game](./0682-baseball-game) | 682. Baseball Game | Easy | Stack | [Python](./0682-baseball-game/0682-baseball-game.py) |
| [0739-daily-temperatures](./0739-daily-temperatures) | 739. Daily Temperatures | Medium | Monotonic Decreasing Stack + Index Tracking | [Python](./0739-daily-temperatures/0739-daily-temperatures.py) |
| [0874-backspace-string-compare](./0874-backspace-string-compare) | 874. Backspace String Compare | Easy | Stack + String Simulation | [Python](./0874-backspace-string-compare/0874-backspace-string-compare.py) |

---

## Hashing

| Folder | Problem | Difficulty | Pattern Used | Solution |
| --- | --- | :---: | --- | :---: |
| [0128-longest-consecutive-sequence](./0128-longest-consecutive-sequence) | 128. Longest Consecutive Sequence | Medium | Hash Set + Sequence Start Detection | [Python](./0128-longest-consecutive-sequence/0128-longest-consecutive-sequence.py) |
| [0136-single-number](./0136-single-number) | 136. Single Number | Easy | Hashing + Frequency Counting | [Python](./0136-single-number/0136-single-number.py) |
| [0217-contains-duplicate](./0217-contains-duplicate) | 217. Contains Duplicate | Easy | Hash Set + Duplicate Detection | [Python](./0217-contains-duplicate/0217-contains-duplicate.py) |
| [0349-intersection-of-two-arrays](./0349-intersection-of-two-arrays) | 349. Intersection of Two Arrays | Easy | Hashing + Set Membership Lookup | [Python](./0349-intersection-of-two-arrays/0349-intersection-of-two-arrays.py) |
| [0380-insert-delete-getrandom-o1](./0380-insert-delete-getrandom-o1) | 380. Insert Delete GetRandom O(1) | Medium | Hash Map + Dynamic Array + Swap and Pop | [Python](./0380-insert-delete-getrandom-o1/0380-insert-delete-getrandom-o1.py) |
| [0383-ransom-note](./0383-ransom-note) | 383. Ransom Note | Easy | Hashing + Frequency Counting + Decrement | [Python](./0383-ransom-note/0383-ransom-note.py) |
| [0782-jewels-and-stones](./0782-jewels-and-stones) | 782. Jewels and Stones | Easy | Hash Set + Membership Lookup | [Python](./0782-jewels-and-stones/0782-jewels-and-stones.py) |
| [1635-number-of-good-pairs](./1635-number-of-good-pairs) | 1635. Number of Good Pairs | Easy | Hashing + Running Frequency Counting | [Python](./1635-number-of-good-pairs/1635-number-of-good-pairs.py) |

*Also uses Hashing:* [0496-next-greater-element-i](./0496-next-greater-element-i) (Stack + Hash Map) and [0904-fruit-into-baskets](./0904-fruit-into-baskets) (Sliding Window + Hash Map).

---

## Arrays

| Folder | Problem | Difficulty | Pattern Used | Solution |
| --- | --- | :---: | --- | :---: |
| [0066-plus-one](./0066-plus-one) | 66. Plus One | Easy | Reverse Carry Propagation | [Python](./0066-plus-one/0066-plus-one.py) |
| [0189-rotate-array](./0189-rotate-array) | 189. Rotate Array | Medium | In-Place Three-Step Reversal | [Python](./0189-rotate-array/0189-rotate-array.py) |
| [0912-sort-an-array](./0912-sort-an-array) | 912. Sort an Array | Medium | Comparison Sorting *(Incomplete)* | [Python](./0912-sort-an-array/0912-sort-an-array.py) |
| [2058-concatenation-of-array](./2058-concatenation-of-array) | 2058. Concatenation of Array | Easy | List Concatenation | [Python](./2058-concatenation-of-array/2058-concatenation-of-array.py) |
| [3515-find-if-digit-game-can-be-won](./3515-find-if-digit-game-can-be-won) | 3515. Find if Digit Game Can Be Won | Easy | Array Traversal + Conditional Summation | [Python](./3515-find-if-digit-game-can-be-won/3515-find-if-digit-game-can-be-won.py) |
| [4502-sum-of-subarray-extremum-ratios-i](./4502-sum-of-subarray-extremum-ratios-i) | 4502. Sum of Subarray Extremum Ratios I *(LC #4144)* | Easy | Nested Subarray Enumeration (Running Min/Max) | [Python](./4502-sum-of-subarray-extremum-ratios-i/4502-sum-of-subarray-extremum-ratios-i.py) |

---

## Strings

| Folder | Problem | Difficulty | Pattern Used | Solution |
| --- | --- | :---: | --- | :---: |
| [0009-palindrome-number](./0009-palindrome-number) | 9. Palindrome Number | Easy | String Conversion + Reverse Comparison | [Python](./0009-palindrome-number/0009-palindrome-number.py) |
| [4264-first-matching-character-from-both-ends](./4264-first-matching-character-from-both-ends) | 4264. First Matching Character From Both Ends | Easy | Two Pointers (Mirror Indices) | [Python](./4264-first-matching-character-from-both-ends/4264-first-matching-character-from-both-ends.py) |

*Other string problems (categorized by primary technique):* [0020-valid-parentheses](./0020-valid-parentheses), [0125-valid-palindrome](./0125-valid-palindrome), [0344-reverse-string](./0344-reverse-string), [0383-ransom-note](./0383-ransom-note), [0394-decode-string](./0394-decode-string), [0782-jewels-and-stones](./0782-jewels-and-stones), [0874-backspace-string-compare](./0874-backspace-string-compare).

---

## Math & Random

| Folder | Problem | Difficulty | Pattern Used | Solution |
| --- | --- | :---: | --- | :---: |
| [0258-add-digits](./0258-add-digits) | 258. Add Digits | Easy | Digit Extraction Loop (Division & Modulo) | [Python](./0258-add-digits/0258-add-digits.py) |
| [0507-perfect-number](./0507-perfect-number) | 507. Perfect Number | Easy | Paired Divisor Enumeration | [Python](./0507-perfect-number/0507-perfect-number.py) |
| [4275-traffic-signal-color](./4275-traffic-signal-color) | 4275. Traffic Signal Color | Easy | Conditional Branching | [Python](./4275-traffic-signal-color/4275-traffic-signal-color.py) |

---

## Practice

| File | Description |
| --- | --- |
| [count-frequency.py](./Practice_codes/count-frequency.py) | Frequency counting using a hash map (dictionary) |
| [stack.py](./Practice_codes/stack.py) | Decode String practice script using a stack |

---

## Notes & Guides

- [HashingCore.md](./HashingCore.md) — Complete hashing interview revision notes
