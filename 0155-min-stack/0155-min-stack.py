class MinStack:

    def __init__(self):
        self.stack=[]
        self.min_stack=[]

    def push(self, value: int) -> None:
        
        if not self.min_stack: # if stack empty append value in both stacks
            self.stack.append(value)
            self.min_stack.append(value)
            
        else :         # stack have value append the value into 
            self.min_stack.append(min(value,self.min_stack[-1]))
            self.stack.append(value)

    def pop(self) -> None:
        if not self.stack:
            pass
        # elif self.stack[-1]!=self.min_stack[-1]:
        #         sel
        #         self.stack.pop()
                
        else:
            self.stack.pop()
            self.min_stack.pop()

    def top(self) -> int:
            if self.stack:
                return self.stack[-1]

    def getMin(self) -> int:
        
        if self.min_stack:
            return self.min_stack[-1]


# Your MinStack object will be instantiated and called as such:
# obj = MinStack()
# obj.push(value)
# obj.pop()
# param_3 = obj.top()
# param_4 = obj.getMin()




# === Revision Notes ===
# Pattern: Stack + Auxiliary Min Stack
#
# Method:
#   - Maintain two stacks: main stack and min_stack.
#   - Main stack stores all pushed values.
#   - min_stack stores the minimum value at each corresponding position.
#   - During push:
#       - Push the value into the main stack.
#       - Push min(value, current minimum) into min_stack.
#   - During pop:
#       - Pop from BOTH stacks on every pop operation.
#       - Both stacks must maintain the same size and corresponding positions.
#   - top(): Return the top element of the main stack.
#   - getMin(): Return the top element of min_stack.
#
# Problem Faced:
#   - Initially thought of popping from min_stack only when
#     the main stack's top value was equal to the current minimum.
#   - This fails because min_stack stores the minimum value
#     at every corresponding stack position, not just unique minimums.
#   - Example:
#       Main stack: [3, 0, 2]
#       Min stack:  [3, 0, 0]
#       After popping 2, both stacks must pop.
#       After popping 0, both stacks must pop.
#       The minimum then correctly becomes 3.
#   - Solution: Always pop from both stacks together.
#
# Time Complexity:
#   - push(): O(1)
#   - pop(): O(1)
#   - top(): O(1)
#   - getMin(): O(1)
#
# Space Complexity: O(n)
# ======================
