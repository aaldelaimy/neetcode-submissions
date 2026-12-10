class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        
        stack = []


        for c in tokens:

            if c == "+":
                second = stack.pop()
                first = stack.pop()

                res = int(first) + int(second)
                stack.append(str(res))
            elif c == '-':
                second = stack.pop()
                first = stack.pop()

                res = int(first) - int(second)
                stack.append(str(res))
            elif c == '*':
                second = stack.pop()
                first = stack.pop()

                res = int(first) * int(second)
                stack.append(str(res))
            elif c == '/':
                second = stack.pop()
                first = stack.pop()

                res = int(int(first) / int(second))
                stack.append(str(res))
            else:
                stack.append(c)
        
        return int(stack[-1])