class Solution:
    def firstUniqueEven(self, nums: list[int]) -> int:
        freq = {}

        for i in nums:
            if i % 2 == 0:
                freq[i] = freq.get(i, 0) + 1

        for i in nums:
            if i % 2 == 0 and freq[i] == 1:
                return i

        return -1