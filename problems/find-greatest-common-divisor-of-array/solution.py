class Solution:
    def findGCD(self, nums: list[int]) -> int:
        nums1=nums.sort()
        a=nums[0]
        b=nums[-1]
        return gcd(a,b)
    

    def gcd(n1:int,n2:int)->int:
        if (a==0):
            return b
        return gcd(b%a,a)        