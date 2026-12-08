class Solution:
    def mySqrt(self, x: int) -> int: 
        left=0
        right=x   
        sqrt=0
        while left<=right:
            mid = (left+right)//2

            s_value=mid*mid
            if s_value==x:
                return mid
            
            elif s_value<x:
                sqrt=mid
                left=mid+1
            elif s_value>x:
                right=mid-1
        return sqrt

"""
Approach: Binary Search on Answer

Goal:
Find the integer square root of x (floor value).
We need the largest integer whose square is <= x.

Logic:
1. Initialize left = 0 and right = x.
2. Calculate mid and its square (mid * mid).
3. If mid * mid == x:
      Exact square root found. Return mid.
4. If mid * mid < x:
      mid is a potential answer.
      Store mid in sqrt.
      Search the right half for a larger valid answer.
5. If mid * mid > x:
      mid is too large.
      Search the left half.

Why store sqrt?
When mid * mid < x, mid is a valid answer,
but a larger valid answer might exist.
So store it and continue searching.

When the loop ends:
Return sqrt, which contains the largest integer
whose square is less than or equal to x.

Time Complexity: O(log x)
Space Complexity: O(1)
"""

# === Revision Notes ===
# Pattern: Binary Search on Answer
#
# Goal:
#   Find the integer square root of x (floor value).
#   We need the largest integer whose square is <= x.
#
# Method:
#   - Initialize left = 0 and right = x.
#   - Calculate mid and mid * mid.
#   - If mid * mid == x, return mid immediately.
#   - If mid * mid < x, mid is a valid candidate.
#     Store it and search the right half for a larger valid answer.
#   - If mid * mid > x, search the left half.
#   - When the loop ends, return the stored candidate.
#
# Time Complexity: O(log x) — binary search on the answer range.
# Space Complexity: O(1) — constant extra variables.
# ======================
