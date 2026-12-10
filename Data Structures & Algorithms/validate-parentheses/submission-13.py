class Solution:
    def isValid(self, s: str) -> bool:
        
        hashmap = {
            ')' : '(',
            ']' : '[',
            '}' : '{'
        }

        stack = []

        for c in s:
            if stack and c in hashmap:
                if stack[-1] != hashmap[c]:
                    return False
                else:
                    stack.pop()
            else:
                stack.append(c)
        
        if not stack:
            return True
        else:
            return False