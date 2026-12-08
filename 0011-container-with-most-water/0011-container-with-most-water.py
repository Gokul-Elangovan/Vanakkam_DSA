class Solution:
    def maxArea(self, heights: list[int]) -> int:
        left=0
        right=len(heights)-1
        max_area=0
        while left<right:
            area=min(heights[left],heights[right])*(right-left)
            # print(area," : ",heights[left],heights[right])
            max_area=max(area,max_area)
            if heights[left]<heights[right]:
                left+=1
            elif heights[left]>heights[right]:
                right-=1
            else:
                left+=1
        return max_area

# === Revision Notes ===
# Pattern: Two Pointers — Opposite Direction (Greedy)
#
# Method:
#   - Start with left and right pointers at both ends of the array.
#   - Calculate area = min(height[left], height[right]) * (right - left).
#   - Update max_area whenever a larger area is found.
#   - Move the pointer at the shorter boundary inward because the width
#     decreases, so only a taller limiting boundary can improve the area.
#   - If both heights are equal, moving either pointer is safe.
#
# Time Complexity: O(N) — both pointers move inward in a single pass.
# Space Complexity: O(1) — constant extra variables.
# Assumption: At least two non-negative heights.
# ======================
