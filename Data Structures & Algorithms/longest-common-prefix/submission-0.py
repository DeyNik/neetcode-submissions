class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        longest_prefix={}
        max_freq=0
        result=""
        for word in strs:
            for i in range(len(word)):
                longest_prefix[(word[i],i)]=longest_prefix.get((word[i],i),0)+1

                max_freq=max(longest_prefix[(word[i],i)], max_freq)

        if max_freq!=len(strs): #if the frequency of similar characters are not the same as the words that means there is no prefix
            return result
        else:
            for key,val in longest_prefix.items():
                if key[1]==0 and val!=max_freq:
                    return result
                elif val==max_freq:
                    result+=key[0]
                else:
                    result+="#"

            result=result.split("#")[0]

            return result

