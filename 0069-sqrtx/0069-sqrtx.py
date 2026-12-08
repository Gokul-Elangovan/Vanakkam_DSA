"""
69. Sqrt(x) — Binary Search on Answer
Time Complexity: O(log x)
Space Complexity: O(1)
"""


class Solution:
    def mySqrt(self, x: int) -> int:
        left = 0
        right = x
        sqrt = 0
        while left <= right:
            mid = (left + right) // 2
            s_value = mid * mid
            if s_value == x:
                return mid
            elif s_value < x:
                sqrt = mid
                left = mid + 1
            else:
                right = mid - 1
        return sqrt
