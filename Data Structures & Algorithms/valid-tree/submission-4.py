class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        
        adj = defaultdict(list)

        for parent, child in edges:
            adj[parent].append(child)
            adj[child].append(parent)
        
        
        visit = set()

        def dfs(node, prev):

            if node in visit:
                return False
            
            visit.add(node)

            for child in adj[node]:
                if child == prev:
                    continue
                
                if not dfs(child, node):
                    return False
                
            return True
        
        
        return dfs(0, -1) and n == len(visit)
