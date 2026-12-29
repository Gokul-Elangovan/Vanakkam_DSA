class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        # set1={}
        # set2={}
        # for val1,val2 in zip(ransomNote,magazine):
        #     if val1 in set1:
        #         set1[val1]+=1
        #     else:
        #         set1[val1]=1
        #     if val2 in set2:
        #         set2[val2]+=1
        #     else:
        #         set2[val2]=1
        # return set1==set2


        # required={}
        available={}

        for val in magazine:
            if val in available:
                available[val]+=1
            else:
                available[val]=1
        # print(available)
        
        for val in ransomNote:
            if available.get(val,0)==0:
                return False
            elif available[val]>0:
                available[val]-=1
        return True