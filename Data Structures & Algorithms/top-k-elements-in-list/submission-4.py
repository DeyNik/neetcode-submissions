class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
       
        """
        Brute Force:
        Store the frequency count in hashmap
        Sort the hashmap using values(frequency count)
        Pick the k elements from last
        """

        hashmap={} #O(n)

        for num in nums:
            hashmap[num]=hashmap.get(num,0)+1 #add 1 to avoid empty occurrence create list

        sorted_dict=sorted(hashmap.items(), key=lambda item: item[1], reverse=True) #O(nlogn)

        res=[]
        for item,key in sorted_dict: #O(n)
            res.append(item)
            if len(res)==k:
                return res
        
        

        return result[:k]