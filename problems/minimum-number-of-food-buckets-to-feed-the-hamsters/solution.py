class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        count=0
        hamster =list(hamsters)
        n=len(hamster)
        for i in range(len(hamsters)):
            if hamsters[i]=='H':
                if i>0 and hamster[i-1]=='B':
                    continue
                elif i<n-1 and hamster[i+1]=='.':
                    hamster[i+1]='B'
                    count+=1
                elif i>0 and hamster[i-1]=='.':
                    hamster[i-1]='B'
                    count+=1 
                else:
                    return -1       

        return count            