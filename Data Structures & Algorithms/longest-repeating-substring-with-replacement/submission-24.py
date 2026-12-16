class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        
        l = 0
        # store freq of letters during a current window
        chars = {}
        longest = 0

        for r in range(len(s)):
            # count the current char in the given window from l to r
            # l starts at 0
            chars[s[r]] = chars.get(s[r], 0) + 1
            # i need to check if my current window is valid or not
            # by this i need to check if the window needs to be moved from the left
            # by one to allow new chars from the left in
            # replacements = window size - max occur of letters
            if r - l + 1 - max(chars.values()) > k:
                # decrease the char on the left counter by one to kick it out of
                # the window
                chars[s[l]] -= 1
                # move the l pointer to the left
                l+=1
            
            longest = max(longest, r - l + 1)

        return longest
            





