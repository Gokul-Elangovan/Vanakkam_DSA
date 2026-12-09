class Solution:
    def mySqrt(self, x: int) -> int: 
        left=1
        right=x
        ans=1
        if x==0:
            return 0
        while left<right :
            mid=(left+right)//2

            if mid>x//mid:
                right=mid
            else:
                ans=mid
                left=mid+1
        return ans


"""
Approach: Binary Search on Answer

Goal:
Find the integer square root of x (floor value).
We need the largest integer whose square is <= x.

Logic:
1. Initialize left = 1 and right = x.
2. Initialize ans = 1 to store the best valid answer.
3. If x == 0, return 0.
4. Calculate mid.
5. Compare mid with x // mid:
      If mid > x // mid:
          mid is too large.
          Search the left half.
      Otherwise:
          mid is a valid answer.
          Store mid in ans.
          Search the right half for a larger valid answer.

Why use x // mid?
Instead of calculating mid * mid, we compare mid with x // mid
to determine whether mid * mid is greater than x.

Why store ans?
When mid is a valid answer, a larger valid answer might still exist.
So store mid and continue searching.

When the loop ends:
Return ans, which stores the largest valid answer found.

Time Complexity: O(log x)
Space Complexity: O(1)
"""
