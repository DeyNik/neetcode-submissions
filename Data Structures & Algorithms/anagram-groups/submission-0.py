class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hash_map={}

        for i in range(0,len(strs)):
            item="".join(sorted(strs[i]))

            if item in hash_map:
                hash_map[item].append(strs[i])
            else:
                hash_map[item]=[]
                hash_map[item].append(strs[i])
            
        return list(hash_map.values())