class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        
        res = []
        heap = []

        
        l = 0
        for r in range(len(nums)):

            heapq.heappush(heap, (-nums[r], r))

            if (r-l+1) == k:
                while heap[0][1] < l:
                    heapq.heappop(heap)
                    
                top = -heap[0][0]
                res.append(top)
                
                l += 1
        
        return res

