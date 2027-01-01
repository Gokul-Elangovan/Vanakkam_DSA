class Solution:
    def addDigits(self, num: int) -> int:
        
        
        while num>9:
            num=int(num/10) + (num%10)           
        return num


# === Revision Notes ===
# Pattern: Digit Extraction Loop (Division and Modulo)
#
# Method:
#   - Loop while num > 9 (more than one digit).
#   - Replace num with int(num/10) + (num%10), which adds the last
#     digit (num % 10) to the remaining prefix (int(num / 10)).
#   - Return num once it is a single digit (<= 9).
#
# Key Observations:
#   - Each step reduces num while preserving num mod 9, so repeatedly
#     peeling off the last digit produces the same final single digit
#     as summing all digits in each round.
#   - int(num / 10) uses floating-point division before truncating;
#     integer floor division (num // 10) avoids float conversion for
#     very large integers.
#
# Time Complexity: O(D) — where D is the number of digits in num
#                  (each step reduces num by one digit order, up to
#                  one extra carry step).
# Space Complexity: O(1) — updates num in place with constant space.
# ======================