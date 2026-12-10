class Solution:
    def isPerfectSquare(self, num: int) -> bool:
        
        left=0
        right=num
        
        while left<=right:
            mid=(left+right)//2
            ans=mid*mid
            # return mid
            if ans == num:
                return True
            elif ans>num:
                right=mid-1
            elif ans<num:
                left=mid+1
        
        return False

# === Revision Notes ===
# Pattern: Binary Search on Answer (Integer Square Root)
#
# Method:
#   - Initialize left = 0 and right = num.
#   - Find mid and calculate its square (mid * mid).
#   - If the square equals num, return True.
#   - If the square is greater than num, move right to mid-1.
#   - If the square is smaller than num, move left to mid+1.
#   - If no matching square is found, return False.
#
# Time Complexity: O(log N) â Search space is reduced by half
#                  in every iteration.
# Space Complexity: O(1) â Only constant extra variables are used.
# ======================