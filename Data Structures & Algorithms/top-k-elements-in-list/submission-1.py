class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        num_count={}
        freq=[[] for i in range(len(nums)+1)]
        
        for num in nums:
            num_count[num]=num_count.get(num,0) + 1
        for key,value in num_count.items():
            freq[value].append(key)

        res=[]
        for i in range(len(freq)-1,0,-1):
            for num in freq[i]:
                res.append(num)
                if len(res) ==k:
                    return res
        
        

        

        return result[:k]