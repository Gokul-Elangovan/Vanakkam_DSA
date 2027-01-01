class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        
        freq={}

        for num in nums:
            if num in freq:
                freq[num]+=1
            else:
                freq[num]=1
        for id,val in freq.items():
            if val==1:
                return id
        return -1


# === Revision Notes ===
# Pattern: Hashing + Frequency Counting
#
# Method:
#   - Initialize an empty dictionary freq to count occurrences.
#   - Traverse nums and increment freq[num] if present, else set to 1.
#   - Traverse freq.items() to check each (element, count) pair.
#   - Return the element whose frequency is 1.
#   - Return -1 if no element appears exactly once.
#
# Key Observations:
#   - A hash map directly counts occurrences without sorting.
#   - This approach trades O(N) extra space for straightforward
#     linear-time lookup (unlike the O(1) space XOR approach).
#
# Time Complexity: O(N) average — one pass to populate freq and
#                  one pass over distinct keys.
# Space Complexity: O(N) — dictionary stores distinct elements.
# ======================
