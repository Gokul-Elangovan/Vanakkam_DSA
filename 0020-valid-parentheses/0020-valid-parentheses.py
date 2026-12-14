class Solution:
    def isValid(self, s: str) -> bool:
        
        stack=[]

        # [ ( ) ]

        for i in s : 

            if i == '{':stack.append('}')
            elif i== '[':stack.append(']')
            elif i== '(':stack.append(')')
            elif not stack or stack.pop() !=i:
                return False
        return not stack


# === Revision Notes ===
# Pattern: Stack + Matching Brackets
#
# Method:
#   - Create an empty stack to track the closing bracket expected next.
#   - For each character in the string:
#       - If it is an opening bracket, push its matching closing bracket.
#       - If it is a closing bracket, check that the stack is not empty and
#         its top matches the current character.
#       - Return False if there is no expected bracket or it does not match.
#       - Otherwise, pop the matched bracket from the stack.
#   - After processing the string, return True only if the stack is empty.
#
# Time Complexity: O(N) â each character is processed once.
# Space Complexity: O(N) â the stack can hold up to N expected brackets.
# ======================