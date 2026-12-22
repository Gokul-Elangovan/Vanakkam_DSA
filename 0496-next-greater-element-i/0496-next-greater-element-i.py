class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:

        stack = []
        mapping = {}

        for num in nums2:

            while stack and num>stack[-1]:
                value=stack.pop()

                mapping[value]=num
            stack.append(num)
            
        result=[]
        for num in nums1:
            result.append(mapping.get(num,-1))        
        return result