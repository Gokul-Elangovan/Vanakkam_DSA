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

                

