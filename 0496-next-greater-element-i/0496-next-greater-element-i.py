class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:

        stack = []
        mapping = {}

        for num in nums2:

            while stack and num>stack[-1]:
                value=stack.pop()

                mapping[value]=num
            stack.append(num)
            
        result=[]
        for num in nums1:
            result.append(mapping.get(num,-1))        
        return result


# === Revision Notes ===
# Pattern: Monotonic Decreasing Stack + Hash Map
#
# Method:
#   - Initialize an empty stack and a dictionary mapping.
#   - Traverse each num in nums2:
#       - While stack is non-empty and num > stack[-1]:
#           - Pop value from stack.
#           - Record mapping[value] = num as its next greater element.
#       - Push num onto stack.
#   - Initialize an empty result list.
#   - For each num in nums1, append mapping.get(num, -1) to result.
#   - Return result.
#
# Key Observations:
#   - The stack stores elements in monotonically decreasing order
#     while they wait for a greater element to the right.
#   - Use while instead of if because one larger number can resolve
#     multiple smaller elements waiting on the stack.
#   - Remaining elements in stack have no next greater element, so
#     mapping.get(num, -1) handles them cleanly with -1.
#
# Time Complexity: O(N + M) average — where N = len(nums2) and
#                  M = len(nums1); each nums2 element is pushed once
#                  and popped at most once, followed by M dict lookups.
# Space Complexity: O(N) — stack and mapping store nums2 elements
#                   (plus O(M) for the output result list).
# ======================