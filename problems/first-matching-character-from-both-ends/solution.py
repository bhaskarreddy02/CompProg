class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        size=float(-inf)
        requiredindex=-1
        for i in range((len(s) + 1) // 2):
            if s[i]==s[len(s)-i-1] and size<len(s[i]):
                size=len(s[i])
                requiredindex=i
        return requiredindex    