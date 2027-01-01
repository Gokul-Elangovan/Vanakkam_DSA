class Solution:
    def numJewelsInStones(self, jewels: str, stones: str) -> int:
        jewels_set=set(jewels)
        sum=0
        for stone in stones:
            if stone in jewels_set:
                sum+=1
        return sum


# === Revision Notes ===
# Pattern: Hash Set + Membership Lookup
#
# Method:
#   - Convert jewels into a hash set (jewels_set) for fast lookups.
#   - Initialize a counter sum = 0.
#   - Iterate through each stone in stones.
#   - If stone is in jewels_set, increment sum by 1.
#   - Return sum.
#
# Key Observations:
#   - Converting jewels to a set gives O(1) average lookup instead
#     of scanning jewels repeatedly in O(J) per stone.
#   - Note: naming the counter sum shadows Python's built-in sum().
#
# Time Complexity: O(J + S) average — where J = len(jewels) and
#                  S = len(stones).
# Space Complexity: O(J) — hash set stores distinct jewel characters.
# ======================