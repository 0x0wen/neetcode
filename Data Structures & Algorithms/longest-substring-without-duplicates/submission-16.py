class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0
        longest = 0
        substring = {}

        for r in range(len(s)):
            if s[r] in substring and substring[s[r]] + 1 > l:
                l = substring[s[r]] + 1
            substring[s[r]] = r
            longest = max(longest, r - l + 1)
        return longest