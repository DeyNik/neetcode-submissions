class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        """
        Using Bubble Sort to find the top k frequent
        """

        #1. Initiate a frequency hashmap
        num_count={}
        #2. Initiate a nested array to hold bubble sort output 
        freq=[[] for i in range(len(nums)+1)]
        
        #3. Compute and store frequency in hashmap
        # pattern {number: count}
        for num in nums:
            num_count[num]=num_count.get(num,0) + 1
        #4. Populate following bubble sort by filling the nested list as:
        # index = count, value at index = [num]
        for key,value in num_count.items():
            freq[value].append(key)

        #5. Now iterate from the end
        res=[]
        for i in range(len(freq)-1,0,-1):
            # For each num in the nested array add to the result
            for num in freq[i]:
                res.append(num)
                #return if we accumulate k number of nums
                if len(res) ==k:
                    return res
        
        

        

        return result[:k]