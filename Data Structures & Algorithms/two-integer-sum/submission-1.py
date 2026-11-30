class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        """
        need hashmap to find the number that can add up to give the target sum
        """
        hashmap={}
        for i in range(len(nums)):
            difference= target - nums[i]

            if difference in hashmap:
                return [hashmap[difference],i]
            
            hashmap[nums[i]]=i