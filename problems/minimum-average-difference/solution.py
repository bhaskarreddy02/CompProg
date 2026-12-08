class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        #prefix sum first
        prefix=0
        n=len(nums)
        total=sum(nums)
        minavgsum=float(inf)
        req=0
        for i in range(0,n):
            prefix+=nums[i]
            leftavg=prefix//(i+1)
            if i==n-1:
                rightavg=0
            else:
                rightavg=(total-prefix)//(n-i-1)

            current=abs(leftavg-rightavg)
            if current<minavgsum:
                minavgsum=current
                req=i
        return req        

