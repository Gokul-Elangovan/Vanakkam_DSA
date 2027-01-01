class Solution:
    def numIdenticalPairs(self, nums: list[int]) -> int:
        
        count=0
        freq={}
        # nums = [1, 2, 3, 1, 1, 3]
        for num in nums:
            
            if num in freq:
                count+=freq[num]
                freq[num]+=1
            else:
                freq[num]=1
        return count


# === Revision Notes ===
# Pattern: Hashing + Running Frequency Counting
#
# Method:
#   - Initialize count = 0 and an empty dictionary freq.
#   - Iterate through each num in nums:
#       - If num is already in freq:
#           - Add freq[num] to count (pairs with all earlier matches).
#           - Increment freq[num] by 1.
#       - Else:
#           - Initialize freq[num] = 1.
#   - Return count.
#
# Key Observations:
#   - Each new occurrence of num forms a good pair with every previous
#     occurrence seen so far, so count grows by freq[num] online.
#   - Avoids a nested O(N^2) double loop and avoids a second pass
#     computing k * (k - 1) // 2 for each frequency.
#
# Time Complexity: O(N) average — single traversal with O(1) average
#                  dictionary operations.
# Space Complexity: O(N) — dictionary stores distinct elements.
# ======================