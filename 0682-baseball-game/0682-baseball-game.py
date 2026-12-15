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