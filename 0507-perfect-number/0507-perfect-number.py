class Solution:
    def checkPerfectNumber(self, num: int) -> bool:
        if num <= 1:
            return False

        sum_val, i = 1, 2

        while i * i <= num:
            if num % i == 0:
                sum_val += i + (num // i if i * i != num else 0)
            i += 1

        return sum_val == num


# === Revision Notes ===
# Pattern: Math + Paired Divisor Enumeration
#
# Method:
#   - If num <= 1, return False immediately.
#   - Initialize sum_val = 1 (proper divisor 1) and i = 2.
#   - Loop while i * i <= num:
#       - If num % i == 0:
#           - Add i to sum_val.
#           - Also add its paired divisor num // i if i * i != num.
#       - Increment i by 1.
#   - Return True if sum_val == num, otherwise False.
#
# Key Observations:
#   - Divisors occur in pairs (i, num // i), so checking only up to
#     sqrt(num) finds all proper divisors.
#   - Checking i * i != num prevents double-counting when num is a
#     perfect square.
#   - Initializing sum_val = 1 and starting i = 2 avoids adding num
#     itself (the pair of 1) as a proper divisor.
#
# Time Complexity: O(sqrt(N)) — loops only while i * i <= num.
# Space Complexity: O(1) — only constant extra variables used.
# ======================