class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        if not strs:
            return ""

        pref = strs[0]
        pref_len = len(pref)

        for s in strs[1:]:
            while pref_len > 0 and pref != s[:pref_len]:
                pref_len -= 1
                pref = pref[:pref_len]
            if pref_len == 0:
                return ""

        return pref

