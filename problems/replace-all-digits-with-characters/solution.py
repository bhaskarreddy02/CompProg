class Solution:
    def replaceDigits(self, s: str) -> str:
        lis=list(s)
        for i in range(len(lis)):
            if lis[i].isnumeric():
                lis[i]=chr(ord(lis[i-1])+int(lis[i]))
        str2=''.join(lis)
        return str2
               
