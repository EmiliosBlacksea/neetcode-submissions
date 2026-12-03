class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        close_to_empty = {'}' : '{', ')' : '(', ']' : '['}
        for c in s:
            if c in close_to_empty:
                if stack and stack[-1] == close_to_empty[c]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(c)
        return len(stack) == 0
                
                    
        