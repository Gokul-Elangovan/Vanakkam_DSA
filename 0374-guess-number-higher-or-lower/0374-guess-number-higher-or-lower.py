# The guess API is already defined for you.
# @param num, your guess
# @return -1 if num is higher than the picked number
#          1 if num is lower than the picked number
#          otherwise return 0
# def guess(num: int) -> int:

class Solution:
    def guessNumber(self, n: int) -> int:
        left=0
        right=n

        while left<=right :
            mid=(left+right)//2

            if guess(mid)==-1:
                right=mid-1
            elif guess(mid)==1:
                left=mid+1
            elif guess(mid)==0:
                return mid

# === Revision Notes ===
# Pattern: Binary Search on Answer
#
# Method:
#   - Initialize left = 1 and right = n.
#   - Find mid to identify the guessed number.
#   - Call guess(mid) to compare mid with the actual picked number.
#   - If guess(mid) == -1, mid is higher than the picked number,
#     so move right to mid-1.
#   - If guess(mid) == 1, mid is lower than the picked number,
#     so move left to mid+1.
#   - If guess(mid) == 0, the guessed number matches the picked
#     number, so return mid.
#
# Time Complexity: O(log N) â Search space is reduced by half
#                  in every iteration.
# Space Complexity: O(1) â Only constant extra variables are used.
# ======================
