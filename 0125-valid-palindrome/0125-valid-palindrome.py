class Solution(object):
    def isPalindrome(self, s):
        """
        :type s: str
        :rtype: bool
        """
        arr=list(s.lower())
        left=0
        right=len(arr)-1
        is_palindrome=True
        while left<right:
            if arr[left].isalnum() and arr[right].isalnum() :
                if arr[left]!=arr[right]:
                    is_palindrome=False
                    break
                else:
                    left+=1
                    right-=1
                    continue
            elif not arr[left].isalnum():
                left+=1
            elif not arr[right].isalnum() :
                right-=1
        return is_palindrome


# === Revision Notes ===
# Pattern: Two Pointers — Opposite Direction (Alphanumeric Filtering)
#
# Method:
#   - Lowercase s and convert it to a character list arr.
#   - Initialize left = 0, right = len(arr) - 1, and is_palindrome = True.
#   - While left < right:
#       - If both arr[left] and arr[right] are alphanumeric:
#           - If they differ, set is_palindrome = False and break.
#           - Otherwise, move both pointers inward (left += 1, right -= 1).
#       - Else if arr[left] is not alphanumeric, increment left to skip it.
#       - Else if arr[right] is not alphanumeric, decrement right to skip it.
#   - Return is_palindrome.
#
# Key Observations:
#   - str.isalnum() checks whether a character is a letter or digit.
#   - Skipping non-alphanumeric characters avoids building a filtered string.
#   - Note: converting s.lower() to list(arr) uses O(N) extra memory
#     (indexing s directly with .lower() on each character would be O(1) space).
#
# Time Complexity: O(N) — lowercasing, list conversion, and one inward scan.
# Space Complexity: O(N) — stores arr = list(s.lower()).
# ======================
