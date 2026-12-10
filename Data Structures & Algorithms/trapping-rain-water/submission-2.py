class Solution:
    def trap(self, height: List[int]) -> int:
        
        res = 0

        l, r = 0, len(height) - 1
        maxL, maxR = height[l], height[r]

        while l < r:

            maxL = max(maxL, height[l])
            maxR = max(maxR, height[r])

            res += (maxL - height[l])
            res += (maxR - height[r])

            if height[l] < height[r]:
                l += 1
            else:
                r -= 1
        
        return res