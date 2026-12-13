class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        first=strs[0]

        for i in range(1,len(strs)):
            temp=""
            second=strs[i]

            j,k=0,0

            while (j<len(first)) and (k<len(second)):
                if first[j]==second[k]:
                    temp+=second[k]
                else:
                    break
                j+=1
                k+=1

            first=temp

        return first

