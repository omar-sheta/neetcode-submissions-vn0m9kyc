class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = set()

        if len(s)<1:
            return 0
        elif len(s) == 1:
            return 1

        l = 0
        longest = 0
        seen.add(s[0])
        for r in range(1, len(s)):
            while s[r] in seen and l<r:
                seen.discard(s[l])
                l+=1
            seen.add(s[r])
            longest = max(longest, r - l + 1)
        return longest
            

            