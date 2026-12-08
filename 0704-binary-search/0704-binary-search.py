""""
Solution  : 

"""

class Solution:
    def search(self, nums: list[int], target: int) -> int:
        left=0
        right=len(nums)-1
        
        while left<=right:
            mid=(left+right)//2
            # print(left,right)
            # print(mid)
            if nums[mid]==target:
                return mid
            elif nums[mid]<target:
                # print(nums[mid])
                left=mid+1
                
            elif nums[mid]>target:
                right=mid-1
            
        return -1

num = [-1,0,3,5,9,12]
# num=[8]
# num=[9]
# num=[10]
num=[10,20]
res=Solution.search(0,num,20)
print(res)

# === Revision Notes ===
# Pattern: Standard Binary Search
#
# Method:
#   - Initialize left = 0 and right = len(nums) - 1.
#   - Continue while left <= right.
#   - Calculate mid = (left + right) // 2.
#   - If nums[mid] equals target, return mid.
#   - If nums[mid] is smaller, move left = mid + 1.
#   - If nums[mid] is larger, move right = mid - 1.
#   - Return -1 when the target is not found.
#
# Time Complexity: O(log N) — search space is halved each iteration.
# Space Complexity: O(1) — iterative binary search.
# Assumption: Input array is sorted.
# ======================
