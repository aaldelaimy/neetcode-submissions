class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        
        adj = defaultdict(list)

        for node, child in edges:
            adj[node].append(child)
            adj[child].append(node)
        
        visit = set()
        def dfs(node):
            
            visit.add(node)

            for neighbor in adj[node]:
                if neighbor in visit:
                    continue
                
                dfs(neighbor)
        

        res = 0
        for i in range(n):
            if i not in visit:
                dfs(i)
                res += 1
        
        return res