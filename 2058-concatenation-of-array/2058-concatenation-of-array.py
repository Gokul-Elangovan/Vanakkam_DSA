class Solution:
    def getConcatenation(self, nums: list[int]) -> list[int]:
        return nums+nums


# === Revision Notes ===
# Pattern: Array + List Concatenation
#
# Method:
#   - Use Python's list concatenation operator (+) to join nums with
#     itself and return the resulting list of length 2 * len(nums).
#
# Key Observations:
#   - nums + nums creates and returns a new list without mutating
#     the original input list.
#
# Time Complexity: O(N) — copies all N elements twice into a new list.
# Space Complexity: O(N) — allocates a new list of size 2N.
# ======================