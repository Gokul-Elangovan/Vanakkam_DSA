class Solution:
    def trafficSignal(self, timer: int) -> str:
        if timer==0:
            return "Green"
        elif timer==30:
            return "Orange"
        elif timer>30 and timer<=90:
            return "Red"
        else:
            return "Invalid"


# === Revision Notes ===
# Pattern: Conditional Branching (If / Elif / Else)
#
# Method:
#   - If timer == 0, return "Green".
#   - Else if timer == 30, return "Orange".
#   - Else if timer > 30 and timer <= 90, return "Red".
#   - Else, return "Invalid".
#
# Key Observations:
#   - Directly maps exact values (0, 30) and the range (30, 90] to
#     their signal colors, catching all other inputs in the else branch.
#
# Time Complexity: O(1) — fixed number of comparisons.
# Space Complexity: O(1) — no extra memory used.
# ======================