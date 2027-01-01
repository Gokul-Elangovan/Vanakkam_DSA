class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        seen=set()

        for val in nums:
            if val in seen:
                return True
            else:
                seen.add(val)
        return False


# === Revision Notes ===
# Pattern: Hash Set + Duplicate Detection
#
# Method:
#   - Initialize an empty hash set seen.
#   - Iterate through each element val in nums.
#   - If val is already in seen, return True immediately.
#   - Otherwise, add val to seen.
#   - Return False if the loop finishes without finding a duplicate.
#
# Key Observations:
#   - Using a set gives O(1) average membership checks and insertions.
#   - Early return stops traversal as soon as the first duplicate appears.
#
# Time Complexity: O(N) average — single pass over nums.
# Space Complexity: O(N) — set stores up to N distinct elements.
# ======================