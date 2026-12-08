class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        
        left=0
        right=len(nums)-1
        if nums[right]<target:
                return right+1
        while left<right :                
            mid=(left+right)//2

            if nums[mid]==target:
                return mid
            elif nums[mid]>target:
                right=mid
            else:
                left=mid+1
        return right

# === Revision Notes ===
# Pattern: Binary Search — Lower Bound
#
# Method:
#   - Search for the first index where nums[index] >= target.
#   - If nums[mid] is greater than target, keep mid as a possible answer
#     by moving right = mid.
#   - Otherwise, move left = mid + 1.
#   - When left == right, the position is the correct insertion index.
#   - The early return handles targets larger than all array elements.
#
# Time Complexity: O(log N) — search interval is halved each iteration.
# Space Complexity: O(1) — constant extra variables.
# Assumption: nums is non-empty in the current implementation.
# ======================
