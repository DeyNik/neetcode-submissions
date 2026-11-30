class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        """
        This method takes O(n) Time and Space Complexity.
        We can avoid the O(n) space? Maybe not :) 
        """
        return not (len(set(nums))==len(nums))
