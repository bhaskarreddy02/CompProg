class Solution:
    def kthFactor(self, n: int, k: int) -> int:
        factors=[]
        for i in range(1, int(math.sqrt(n)) + 1):
            if n%i==0:
                factors.append(i)

        large=[]

        for i in factors:
            if i!=n//i:
                large.append(n//i)  
        factors+=large[::-1]          
        if len(factors)>=k:
            return factors[k-1]
        return -1            