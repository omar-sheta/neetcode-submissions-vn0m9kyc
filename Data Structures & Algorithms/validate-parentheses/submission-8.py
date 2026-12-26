class Solution:
    def isValid(self, s: str) -> bool:
        open_brackets = {'(', '[', '{'}
        brackets = {')':'(', '}':'{', ']':'['}
        stack = deque()
        for b in s:
            if b in open_brackets:
                stack.append(b)
            else:
                if stack and brackets[b] == stack[-1]:
                    stack.pop()
                else:
                    return False
        
        return len(stack) == 0

