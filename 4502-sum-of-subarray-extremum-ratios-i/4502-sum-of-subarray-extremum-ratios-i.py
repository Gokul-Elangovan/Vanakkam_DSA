class Solution:
    def extremumRatioSum(self, nums: list[int]) -> float:


    
        res=0.0
        
        for i in range(0,len(nums)):
            mn=mx=nums[i]
            for j in range(i,len(nums)):
                mx=max(mx,nums[j])
                mn=min(mn,nums[j])
                res+=(mx/mn)
                print(i,j)
                
        return res


# === Revision Notes ===
# Pattern: Array — Nested Subarray Enumeration with Running Min/Max
#
# Method:
#   - Initialize res = 0.0 to accumulate extremum ratios.
#   - Outer loop fixes subarray start index i and initializes mn = mx = nums[i].
#   - Inner loop expands subarray end index j from i to len(nums) - 1:
#       - Update mx = max(mx, nums[j]) and mn = min(mn, nums[j]).
#       - Add exact float ratio mx / mn to res.
#       - Print (i, j) (debug log left in code).
#   - Return res.
#
# Key Observations:
#   - Maintaining running mn and mx while extending j avoids rescanning
#     each subarray (O(N^2) instead of O(N^3)).
#   - Constraints guarantee nums[i] >= 1, so division by zero cannot occur.
#   - Note: print(i, j) inside the inner loop adds I/O overhead.
#   - LeetCode frontend problem #4144 (questionId 4502).
#
# Time Complexity: O(N^2) — visits all N * (N + 1) / 2 subarrays with
#                  O(1) min/max updates each.
# Space Complexity: O(1) — only constant extra variables used.
# ======================
