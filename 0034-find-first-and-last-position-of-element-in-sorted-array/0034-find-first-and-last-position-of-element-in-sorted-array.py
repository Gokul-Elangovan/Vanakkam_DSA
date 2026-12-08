class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        # nums = [5,7,7,8,8,10]

        left=0
        right=len(nums)
        first=-1
        last=-1
        while left<right:
            mid=(left+right)//2

            if nums[mid]<target:
                left=mid+1
            elif nums[mid]==target:
                first=mid
                right=mid
            elif nums[mid]>target:
                right=mid
        left=0
        right=len(nums)
        while left<right :
            mid =(left+right)//2

            if nums[mid]<target:
                left=mid+1
            elif nums[mid]==target:
                last=mid
                left=mid+1
            elif nums[mid]>target:
                right=mid
        
        return first,last

# === Revision Notes ===
# Pattern: Binary Search — First and Last Occurrence
#
# Method:
#   - Perform two independent binary searches.
#   - First search:
#       When nums[mid] == target, store mid and move right = mid
#       to continue searching for an earlier occurrence.
#   - Second search:
#       When nums[mid] == target, store mid and move left = mid + 1
#       to continue searching for a later occurrence.
#   - If the target does not exist, both values remain -1.
#
# Time Complexity: O(log N) — two binary searches.
# Space Complexity: O(1) — constant extra variables.
# Assumption: Array is sorted in non-decreasing order.
# ======================
