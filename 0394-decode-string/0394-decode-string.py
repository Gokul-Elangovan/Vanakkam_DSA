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