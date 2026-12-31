class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        charSet = []
        maxLen = 0
        l, r = 0, 0

        for i in range(len(s)):
            if s[i] in charSet:
                while s[i] in charSet:
                    charSet.pop(0)
            charSet.append(s[i])
            maxLen = max(maxLen, len(charSet))
            r+=1
        print(charSet)
        return maxLen
            