class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        
        check = defaultdict(int)
        seen = defaultdict(int)
        
        n = len(s1)
        for i in range(n):
            check[s1[i]] += 1
        
        l = 0
        for r in range(len(s2)):

            if s2[r] not in s1:
                continue
            
            while r < len(s2) and s2[r] in s1:
                seen[s2[r]] += 1
                if seen == check:
                    return True
                r += 1
            
            else:
                seen = defaultdict(int)
                l = r
        return False
            
            

