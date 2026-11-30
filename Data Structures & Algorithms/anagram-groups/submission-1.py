class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = defaultdict(list)
        for str in strs:
            key="".join(sorted(str))
            groups[key].append(str)

        result = list(groups.values())
        return result