"""

189. Rotate Array

Solution: 
1. Reverse the entire array once
2. Reverse the first k element
3. reverse the elements from k to n once to restore the actual order

Time complexity  : O(N)
Space complexity : O(1)
 """


class Solution:

    def reverse(nums,left,right):
        while left<right:
            temp=nums[left]
            nums[left]=nums[right]
            nums[right]=temp
            left+=1
            right-=1
        return nums
    def rotate(self, nums: list[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        k=k%len(nums)
        if len(nums)==0:
            return 
        Solution.reverse(nums,0,len(nums)-1)
        Solution.reverse (nums,0,k-1)
        Solution.reverse(nums,k,len(nums)-1)

# === Revision Notes ===
# Pattern: Array Manipulation — In-Place Three-Step Reversal
#
# Method:
#   - Normalize k using k = k % len(nums).
#   - Reverse the entire array.
#   - Reverse the first k elements.
#   - Reverse the remaining elements from k to n-1.
#   - This restores the correct order after rotating right by k positions.
#
# Time Complexity: O(N) — three in-place reversals.
# Space Complexity: O(1) — swaps are performed in-place.
#
# Important Edge Case:
#   - Check whether nums is empty BEFORE calculating k % len(nums).
#   - Otherwise, an empty array causes ZeroDivisionError.
# ======================
