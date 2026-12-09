class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        heap = []

        hm = defaultdict(int)

        for n in nums:
            hm[n] += 1
        
        for key, value in hm.items():
            heapq.heappush(heap, (value, key))

            if len(heap) > k:
                heapq.heappop(heap)
        
        res = []

        for freq, num in heap:
            res.append(num)
        
        return res

            