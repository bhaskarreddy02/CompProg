class Solution:
    def maxAscendingSum(self, nums: list[int]) -> int:
        maximum=nums[0]
        count=nums[0]
        for i in range(1,len(nums)):
            if nums[i]>nums[i-1]:
                count=count+nums[i]
                
            else:
                count=nums[i]
            maximum = max(maximum, count)
        return maximum        