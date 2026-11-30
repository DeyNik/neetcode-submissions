class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashmap={}
        for i,x in enumerate(nums):
            needed=target-x

            if needed in hashmap:
                return [hashmap[needed],i]
            
            hashmap[x]=i