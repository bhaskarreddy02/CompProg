class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums2=[]
        for i in range(len(nums)):
            nums2.append(abs(nums[i]))
        nums2.sort()
        return nums2[-1]*nums2[-2]*10**5        