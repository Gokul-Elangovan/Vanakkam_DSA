class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        stack=[]
        for operand in tokens :
            if operand in ('*','/','+','-'):
                first=int(stack.pop())
                second=int(stack.pop())
            if operand == '*' :
                stack.append(second*first)
            elif operand == '/' : 
                stack.append(int(second/first))                
            elif operand == '-' :
                stack.append(second-first)                
            elif operand == '+' :
                stack.append(second+first)         
            else:
                stack.append(int(operand))
            # print(stack)
        return int(stack[-1])

# === Revision Notes ===
# Pattern: Stack + Reverse Polish Notation (RPN)
#
# Method:
#   - Loop through the tokens and check their values.
#   - If the token is an operator (+, -, *, /), pop the
#     top two elements and store them as right and left.
#   - Perform the operation using left and right operands.
#   - Since both elements are already popped, directly
#     push the calculated result into the stack.
#   - If the token is a number, convert it to int and push.
#   - Return the remaining element in the stack.
#
# Note:
#   - Use int(left / right) to truncate towards zero.
#   - Avoid // because it rounds down negative values.
#   - Maintain operand order for subtraction and division.
#   - Always store integer values in the stack.
#
# Time Complexity: O(N)
# Space Complexity: O(N)
# ======================