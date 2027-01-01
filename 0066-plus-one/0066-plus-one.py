class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        for i in range(len(digits) - 1, -1, -1):
            if digits[i] < 9:
                digits[i] += 1
                return digits

            digits[i] = 0

        return [1] + digits


# === Revision Notes ===
# Pattern: Array Traversal — Reverse Carry Propagation
#
# Method:
#   - Iterate backward from the last index (len(digits) - 1) down to 0.
#   - If digits[i] < 9:
#       - Increment digits[i] by 1 and return digits immediately.
#   - Otherwise (digits[i] == 9):
#       - Set digits[i] = 0 to propagate the carry left.
#   - If the loop completes (all digits were 9), return [1] + digits.
#
# Key Observations:
#   - Avoids converting the entire digit array to an integer and back.
#   - Early return handles common cases without scanning earlier digits.
#   - Only allocates a new list when every digit is 9 (e.g., [9, 9] -> [1, 0, 0]).
#
# Time Complexity: O(N) — single reverse pass in the worst case.
# Space Complexity: O(1) auxiliary when modified in-place; O(N) when
#                   all digits are 9 and [1] + digits creates a new list.
# ======================
