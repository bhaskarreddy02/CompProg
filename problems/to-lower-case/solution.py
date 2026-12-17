class Solution:
    def toLowerCase(self, s: str) -> str:
        lis=list(s)
        for i in range(len(lis)):
            if ord(lis[i])>=65 and ord(lis[i])<=90:
                lis[i]=chr(ord(lis[i])+32)
        str2=''.join(lis)        
        return str2

