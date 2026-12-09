class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        hashmap = defaultdict(list)

        for s in strs:

            key = [0] * 26
            for c in s:
                key[ord('z') - ord(c)] += 1
            
            hashmap[tuple(key)].append(s)
        
        return list(hashmap.values())