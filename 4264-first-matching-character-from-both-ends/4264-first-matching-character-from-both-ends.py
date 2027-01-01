class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        left=0
        right=len(s)-left-1

        while left<=right:
            
            if s[left]==s[right]:
                return left
            left+=1
            right=len(s)-left-1
            
        return -1


# === Revision Notes ===
# Pattern: Two Pointers (Mirror Indices)
#
# Method:
#   - Initialize left = 0 and right = len(s) - left - 1.
#   - Loop while left <= right:
#       - If s[left] == s[right], return left immediately.
#       - Increment left by 1 and recompute right = len(s) - left - 1.
#   - Return -1 if no mirror pair matches.
#
# Key Observations:
#   - Scanning from left = 0 inward guarantees the first match found
#     is the smallest valid index.
#   - Using left <= right handles odd-length strings where the middle
#     character compares against itself (left == right).
#
# Time Complexity: O(N) — checks at most N/2 + 1 positions.
# Space Complexity: O(1) — only constant pointer variables used.
# ======================