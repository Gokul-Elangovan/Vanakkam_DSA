class Solution:
    def dailyTemperatures(self, temp: list[int]) -> list[int]:
        
        stack=[]
        result=[0]*len(temp)
        for i in range(len(temp)):
            while stack and temp[i]>temp[stack[-1]]:
                value=stack.pop()
                result[value]=i-value
            stack.append(i)

        return result


# === Revision Notes ===
# Pattern: Monotonic Decreasing Stack + Index Tracking
#
# Method:
#   - Initialize the result array with zeros.
#   - Maintain a stack of indices whose warmer days are not yet found.
#   - Traverse the temperature array from left to right.
#   - While the current temperature is greater than the temperature
#     at the top of the stack:
#       - Pop the previous index from the stack.
#       - Calculate the waiting days: current_index - previous_index.
#       - Store the difference at the previous index in the result.
#   - Push the current index onto the stack.
#   - Remaining indices have no warmer day, so their answers remain 0.
#
# Key Observations:
#   - Store indices instead of temperatures to calculate distances.
#   - Use while instead of if because one warmer day can resolve
#     multiple previous days.
#   - Equal temperatures do not count as warmer temperatures.
#   - The stack maintains temperatures in non-increasing order.
#
# Time Complexity: O(N) — each index is pushed once and popped
# at most once (amortized analysis).
#
# Space Complexity: O(N) — auxiliary stack space.
# ======================
                

