class Solution:
    def canAliceWin(self, nums: List[int]) -> bool:

        single_digit=0
        double_digit=0
        
        for i in range(0,len(nums)):
            if nums[i]<=9:
                single_digit+=nums[i]
                
            elif nums[i]>=10:
                double_digit+=nums[i]
                # return nums[i]
        # return single_digit,double_digit

        if single_digit>double_digit or single_digit<double_digit :
            return True
        return False


# === Revision Notes ===
# Pattern: Array Traversal + Conditional Summation
#
# Method:
#   - Initialize single_digit = 0 and double_digit = 0.
#   - Iterate over nums by index from 0 to len(nums) - 1:
#       - If nums[i] <= 9, add it to single_digit.
#       - Else if nums[i] >= 10, add it to double_digit.
#   - Return True if single_digit > double_digit or
#     single_digit < double_digit; otherwise return False.
#
# Key Observations:
#   - Alice can choose whichever group has the strictly larger sum,
#     so she wins whenever the two sums are not equal.
#   - The condition is logically equivalent to single_digit != double_digit.
#
# Time Complexity: O(N) — single pass over nums.
# Space Complexity: O(1) — only two integer accumulators used.
# ======================
