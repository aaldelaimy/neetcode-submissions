class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        
        dist = {k : 0}

        heap = [(k, 0)]

        adj = defaultdict(list)

        for u, v, t in times:
            adj[u].append((v, t))

        while heap:

            node, cost = heapq.heappop(heap)

            if dist[node] < cost:
                continue
            
            for neighbor, weight in adj[node]:
                newCost = cost + weight

                if newCost < dist.get(neighbor, float('inf')):
                    dist[neighbor] = newCost
                    heapq.heappush(heap, (neighbor, newCost))
        
        if len(dist) < n:
            return -1
        
        return max(dist.values())
