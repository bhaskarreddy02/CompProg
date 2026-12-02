class Solution:
    def minimumIndex(self, capacity: list[int], itemSize: int) -> int:
        validboxweight =float(inf)
        req=-1
        for i in range(len(capacity)):
            if capacity[i]>=itemSize and validboxweight>capacity[i]:
                validboxweight=capacity[i]
                req=i
        return req