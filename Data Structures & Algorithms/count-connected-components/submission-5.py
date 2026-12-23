class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        
        par = [i for i in range(n)]
        size = [1] * n

        def find(n):

            if par[n] == n:
                return par[n]
            else:
                par[n] = find(par[n])
            
            return par[n]

        def union(a, b):

            parA = find(a)
            parB = find(b)

            if parA == parB:
                return 0
            
            if size[parA] < size[parB]:
                par[parA] = par[parB]
                size[parB] += size[parA]
            else:
                par[parB] = par[parA]
                size[parA] += size[parB]

            return 1

        res = n
        for n1, n2 in edges:
            res -= union(n1, n2)

        return res