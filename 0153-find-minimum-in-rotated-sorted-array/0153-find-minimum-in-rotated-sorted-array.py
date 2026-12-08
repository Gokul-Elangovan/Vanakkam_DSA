class Solution:
    def findMin(self, nums: list[int]) -> int:

        left=0
        right=len(nums)-1
        min_value=nums[left]
        while left < right:
            mid = (left + right) // 2

            if nums[mid] > nums[right]:
                left = mid + 1
            else:
                right = mid

        return nums[left]

# === Revision Notes ===
# Pattern: Modified Binary Search — Rotated Sorted Array
#
# Method:
#   - Compare nums[mid] with nums[right].
#   - If nums[mid] > nums[right], the minimum must be on the right.
#     Move left = mid + 1.
#   - Otherwise, the minimum is at mid or somewhere to its left.
#     Move right = mid.
#   - When left == right, that position contains the minimum.
#
# Time Complexity: O(log N) — search interval is halved each iteration.
# Space Complexity: O(1) — constant extra variables.
# Assumption: Array is non-empty and contains distinct elements.
# ======================
