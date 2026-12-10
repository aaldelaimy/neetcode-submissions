class Solution:
    def minWindow(self, s: str, t: str) -> str:
        
        check = defaultdict(int)
        seen = defaultdict(int)

        res = ""
        resLen = float('inf')

        for i in range(len(t)):
            check[t[i]] += 1
        
        l = 0
        have, need = 0, len(check)

        for r in range(len(s)):

            seen[s[r]] += 1

            if s[r] in t and seen[s[r]] == check[s[r]]:
                have += 1
            
            while have == need:

                if (r - l + 1) < resLen:
                    res = s[l:r+1]
                    resLen = (r-l+1)
                
                seen[s[l]] -= 1

                if s[l] in t and seen[s[l]] < check[s[l]]:
                    have -= 1
                
                l += 1
            
        return res
        