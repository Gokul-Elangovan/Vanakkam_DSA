class Solution(object):
    def twoSum(self, numbers, target):
        """
        :type numbers: List[int]
        :type target: int
        :rtype: List[int]
        dry run : nums=[2,7,11,15] target 9 it should return the index.index start from 
        """
        left=0
        right=len(numbers)-1
        while left<right:
            sum=numbers[left]+numbers[right]
            if target==sum:
                left+=1
                right+=1
                return left,right
            elif target<sum:
                right-=1
            elif target > sum :
                left+=1


# === Revision Notes ===
# Pattern: Two Pointers — Opposite Direction (Sorted Array)
#
# Method:
#   - Initialize left = 0 and right = len(numbers) - 1.
#   - While left < right:
#       - Compute sum = numbers[left] + numbers[right].
#       - If target == sum, convert both pointers to 1-indexed
#         (left += 1, right += 1) and return (left, right).
#       - If target < sum, decrement right to decrease the sum.
#       - If target > sum, increment left to increase the sum.
#
# Key Observations:
#   - Because numbers is sorted in non-decreasing order, moving left
#     rightward always increases or maintains the sum, and moving right
#     leftward always decreases or maintains it.
#   - Note: sum shadows Python's built-in sum(), and return left, right
#     returns a tuple (accepted by LeetCode's judge).
#
# Time Complexity: O(N) — single inward pass over numbers.
# Space Complexity: O(1) — only constant pointer variables used.
# ======================
