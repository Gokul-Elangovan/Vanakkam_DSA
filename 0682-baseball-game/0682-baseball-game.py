class Solution:
    def calPoints(self, operations: list[str]) -> int:
        
        stack=[]
        for ch in operations:
                          
            if ch == 'C':
                stack.pop()
            elif ch == 'D':
                value=2* int(stack[-1])
                
                stack.append(value)
            elif ch =='+':
                value = int(stack[-1])+int(stack[-2])
                stack.append(value)
            else:
                stack.append(int(ch))

        return sum(stack)

# === Revision Notes ===
# Pattern: Stack
#
# Method:
#   - Create an empty stack.
#   - Iterate through operations.
#   - C: Remove the last element using pop().
#   - D: Double the last element and append.
#   - +: Add the last two elements and append.
#   - Otherwise, convert the operation to int and append.
#   - Return sum(stack).
#
# Problem Faced:
#   - Tried converting operations to integers initially.
#   - Special commands caused ValueError.
#   - Moved integer conversion into the final else condition.
#
# Time Complexity: O(n)
# Space Complexity: O(n)
# ======================