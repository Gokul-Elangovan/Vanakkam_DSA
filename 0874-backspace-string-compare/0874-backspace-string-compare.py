class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        def process(string):
            stack=[]
            for char in string:
                if char !='#':
                    stack.append(char)
                elif stack:
                    stack.pop()
            return stack
        
        return process(s)==process(t)


# === Revision Notes ===
# Pattern: Stack + String Simulation
#
# Method:
#   - Define a helper function process(string):
#       - Initialize an empty stack.
#       - Traverse each char in string:
#           - If char != '#', push char onto stack.
#           - Else if stack is non-empty, pop the last character.
#       - Return the resulting stack.
#   - Call process(s) and process(t) and return whether they match.
#
# Key Observations:
#   - A stack naturally models backspace behavior (LIFO removal).
#   - Guarding pop() with elif stack prevents an IndexError when
#     '#' appears on an empty stack.
#   - Comparing the two resulting lists avoids an extra join().
#
# Time Complexity: O(N + M) — where N = len(s) and M = len(t);
#                  each string is scanned once and stacks are compared.
# Space Complexity: O(N + M) — stores processed characters for s and t.
# ======================