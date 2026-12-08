class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        triplets=[]
        for standard in range(0,len(nums)-2):
            if standard>0 and nums[standard]==nums[standard-1]:
                continue
            left=standard+1
            right=len(nums)-1

            while left<right:
                sum_value=nums[standard]+nums[left]+nums[right]

                if sum_value<0:
                    left+=1
                elif sum_value>0:
                    right-=1
                elif sum_value==0:
                    triplets.append([nums[standard],nums[left],nums[right]])
                    right-=1
                    left+=1
                    while left<right and nums[left]==nums[left-1]:
                        left+=1
                        
                    while left<right and nums[right]==nums[right+1]:
                        right-=1
                        
        return triplets

# === Revision Notes ===
# Pattern: Sorting + Fixed Anchor + Two Pointers
#
# Method:
#   - Sort the array to make two-pointer searching possible.
#   - Fix one element as the anchor and search the remaining elements.
#   - If the sum is less than zero, move left forward.
#   - If the sum is greater than zero, move right backward.
#   - If the sum is zero, store the triplet and move both pointers.
#   - Skip duplicate anchor and pair values to avoid duplicate triplets.
#
# Time Complexity: O(N^2) — sorting plus one two-pointer scan per anchor.
# Space Complexity: O(1) auxiliary, excluding output and sorting internals.
# ======================
