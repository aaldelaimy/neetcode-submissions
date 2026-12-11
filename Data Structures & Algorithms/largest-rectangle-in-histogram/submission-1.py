class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        
        stack = []
        res = 0

        for i, h in enumerate(heights):
            curr = i

            while stack and stack[-1][1] > h:
                index, height = stack.pop()
                res = max(res, height * (i - index))
                curr = index
            stack.append((curr, h))
        
        end = len(heights)
        for i, h in stack:
            res = max(res, h * (end - i))
        return res