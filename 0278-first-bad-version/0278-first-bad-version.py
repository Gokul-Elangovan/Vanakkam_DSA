# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        
        left=1
        right=n
        first_bad=right
        while left<right:
            mid=(left+right)//2

            if isBadVersion(mid):
                first_bad=mid
                right=mid
            else:
                left=mid+1
        return first_bad

# === Revision Notes ===
# Pattern: Binary Search on Monotonic Predicate — First True
#
# Method:
#   - Versions before the first bad version return False.
#   - The first bad version and all subsequent versions return True.
#   - If isBadVersion(mid) is True:
#       Store mid as a candidate and search left.
#       right = mid
#   - If isBadVersion(mid) is False:
#       Discard mid and everything before it.
#       left = mid + 1
#   - When the loop ends, the candidate is the first bad version.
#
# Time Complexity: O(log N) — each API call halves the search range.
# Space Complexity: O(1) — constant extra variables.
# ======================
