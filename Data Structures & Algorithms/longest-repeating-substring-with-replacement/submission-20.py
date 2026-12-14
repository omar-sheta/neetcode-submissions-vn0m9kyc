class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        
        l = 0
        chars = {}
        longest = 0

        for r in range(len(s)):
            chars[s[r]] = chars.get(s[r], 0) + 1

            if r - l + 1 - max(chars.values()) > k:
                chars[s[l]] -= 1
                l +=1
            # print(r,l)
            longest = max(longest, r - l + 1)

            

        return longest




        