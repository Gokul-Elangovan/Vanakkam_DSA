string="banana"
# {'b': 1, 'a': 3, 'n': 2}

freq={}
for ch in string:
    if ch in freq:
        freq[ch]=freq[ch]+1
    else:
        freq[ch]=1

print(freq)

# === Revision Notes ===
# Pattern: Frequency Counting — Hash Map
#
# Core Idea:
#   Store how many times each element appears in the input.
#
# Method:
#   - Create an empty dictionary.
#   - Traverse the array.
#   - Increase the count for an existing key.
#   - Initialize the count to 1 for a new key.
#
# Time Complexity: O(N) average — one traversal with average O(1)
# dictionary operations.
# Space Complexity: O(K) — K represents the number of distinct elements.
# ======================
