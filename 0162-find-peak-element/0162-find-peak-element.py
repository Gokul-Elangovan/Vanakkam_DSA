class Solution:
    def findPeakElement(self, nums: list[int]) -> int:
        
        left=0
        right=len(nums)-1
        
        while left<right:
            mid=(left+right)//2

            if nums[mid]>nums[mid+1]:
                right=mid
            else:
                left=mid+1
        return left
# === Revision Notes ===
# Pattern: Binary Search
#
# Method:
#   - Initialize left = 0 and right = len(nums)-1
#   - Use while left < right
#   - Find mid value
#   - Compare mid value with its right neighbour (mid+1)
#
#   - If nums[mid] > nums[mid+1]:
#       Move right = mid because the slope is decreasing.
#       A peak can be at mid or somewhere on the left side.
#
#   - If nums[mid] < nums[mid+1]:
#       Move left = mid+1 because the slope is increasing.
#       A peak must exist somewhere on the right side.
#
#   - When left == right, the remaining index is the peak.
#   - Return left.
#
# Important:
#   - We use right = mid instead of mid-1 because mid
#     itself can be the peak.
#   - We use left = mid+1 because mid cannot be the peak
#     when its right neighbour is greater.
#   - Boundary elements are also considered potential peaks.
#   - Conceptually, elements outside the array are negative infinity.
#
# Time Complexity: O(log N) â search interval is halved each iteration.
# Space Complexity: O(1) â constant extra variables.
# Assumption: Array is non-empty and adjacent elements are different.
# ======================