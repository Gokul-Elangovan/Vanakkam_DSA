class Solution:
    def isPalindrome(self, x: int) -> bool:
        s = str(x)
        return s == s[::-1]


# === Revision Notes ===
# Pattern: String Conversion + Reverse Comparison
#
# Method:
#   - Convert the integer x into a string s.
#   - Reverse the string using slicing (s[::-1]).
#   - Compare the original string with its reversed copy.
#   - Return True if they match, otherwise False.
#
# Key Observations:
#   - Negative numbers include the '-' sign, so reversing puts '-'
#     at the end and naturally returns False.
#   - Relies on Python string slicing rather than digit-by-digit math.
#
# Time Complexity: O(D) — where D is the number of digits in x
#                  (conversion, reversal, and comparison).
# Space Complexity: O(D) — stores the string and its reversed copy.
# ======================