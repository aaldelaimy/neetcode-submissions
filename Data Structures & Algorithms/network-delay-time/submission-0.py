class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        
        adj = defaultdict(list)

        for u, v, t in times:
            adj[u].append((v, t))
        
        dist = {k : 0}

        heap = [(0, k)]

        while heap:

            cost, node = heapq.heappop(heap)

            if cost > dist[node]:
                continue

            for neighbor, weight in adj[node]:

                newCost = cost + weight

                if newCost < dist.get(neighbor, float('inf')):
                    dist[neighbor] = newCost
                    heapq.heappush(heap, (newCost, neighbor))
        
        if len(dist) < n:
            return -1
            
        return max(dist.values())

