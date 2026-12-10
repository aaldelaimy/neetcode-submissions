class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        
        hashmap = defaultdict(int)

        l = 0

        res = 0
        for r in range(len(s)):
            
            hashmap[s[r]] += 1
            subs = (r - l + 1) - max(hashmap.values())

            if subs > k:
                while subs > k:
                    hashmap[s[l]] -= 1
                    
                    if hashmap[s[l]] == 0:
                        del hashmap[s[l]]
                    
                    l += 1
                    subs = (r - l + 1) - max(hashmap.values())
            
            res = max(res, r - l + 1)
        
        return res