class Solution:
    def decodeString(self, s: str) -> str:
        stack=[]
        temp=''
        res=''
        for ch in s :
            
            # res=''

            if ch!=']':
                stack.append(ch)
            else:
                temp=''
                while stack[-1]!='[':
                    # value=stack
                    temp=stack.pop()+temp
                stack.pop()
                num=""
                while stack and stack[-1].isdigit():
                    num=stack.pop()+num
                        # print(f"{num} : Number")
                repeated=int(num)*temp     
                stack.append(repeated)  
           
                
         
        return "".join(stack)


# === Revision Notes ===
# Pattern: Stack + Nested Pattern Expansion
#
# Method:
#   - Initialize an empty stack.
#   - Traverse each character ch in s:
#       - If ch is not ']', push ch onto stack.
#       - If ch == ']':
#           - Reset temp = ''.
#           - Pop characters until '[' and prepend each to temp.
#           - Pop the '[' delimiter from stack.
#           - Pop consecutive digit characters (while stack is
#             non-empty and top is a digit) and prepend each to num.
#           - Repeat temp int(num) times and push the result onto stack.
#   - Join all elements in stack and return the final string.
#
# Key Observations:
#   - Prepending (stack.pop() + temp and stack.pop() + num) restores
#     the original character order and multi-digit count order.
#   - Pushing the expanded substring back onto stack naturally handles
#     nested brackets (e.g., 3[a2[c]]).
#   - Checking stack before stack[-1].isdigit() avoids an IndexError
#     when a number starts at the bottom of the stack.
#   - Note: res and the initial temp outside the loop are unused.
#
# Time Complexity: Proportional to the decoded output length M, plus
#                  overhead from repeated immutable string prepending
#                  (stack.pop() + temp and stack.pop() + num).
# Space Complexity: O(M) — stack stores intermediate and expanded
#                   substrings up to the decoded string length.
# ======================