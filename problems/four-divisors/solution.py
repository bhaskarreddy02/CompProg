class Solution:
    def sumFourDivisors(self, nums: List[int]) -> int:
        total=0
        for n in nums:

            count=0
            divisorsum=0
            for i in range(1,int(sqrt(n)+1)):
                if n%i==0:
                    count+=1
                    divisorsum+=i
                    if i!=n//i:
                        count+=1
                        divisorsum+=n//i
                if count>4:
                    
                    break
            if count==4:
                total+=divisorsum
        return total                       

            