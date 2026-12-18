class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        
        par = [i for i in range(n)]
        size = [1] * len(par)

        def find(node):

            if par[node] != node:
                par[node] = find(par[node])
            
            return par[node]
        
        def union(node1, node2):

            n1 = find(node1)
            n2 = find(node2)

            if n1 == n2:
                return 0
            
            if size[n1] > size[n2]:
                par[n2] = n1
                size[n1] += size[n2]
            else:
                par[n1] = n2
                size[n2] += size[n1]
            
            return 1
        
        res = n

        for node1, node2 in edges:
            res -= union(node1, node2)
        
        return res


