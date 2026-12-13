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
            if s[r] not in substring:
                substring[s[r]] = r
                r += 1
                maxlen = max(maxlen, len(substring))
            else:
                for i in range(l, substring[s[r]]):
                    del substring[s[i]]
                l = substring[s[r]] + 1
                substring[s[r]] = r
                r += 1
        return maxlen