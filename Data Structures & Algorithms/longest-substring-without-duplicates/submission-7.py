class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l, r = 0, 1
        substring = {}
        if len(s) < 1:
            return 0
        else:
            substring[s[l]] = l
        maxlen = 1
        while r < len(s):
            while s[r] in substring:
                del substring[s[l]]
                l += 1
            substring[s[r]] = r
            r += 1
            maxlen = max(maxlen, len(substring))
        return maxlen