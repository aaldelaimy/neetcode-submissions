class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        
        stack = []
        res = [0] * len(temperatures)

        for i, n in enumerate(temperatures):

            if stack:
                curr = i
                while stack and stack[-1][0] < n:
                    newT, newI = stack.pop()

                    res[newI] = curr - newI
                
            
            stack.append((n, i))
        
        return res