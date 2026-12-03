class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums)<=1:
            return len(nums)

        unique_nums=sorted(set(nums))
        max_count=1
        curr_count=1
        for i in range(1, len(unique_nums)):
            if abs(unique_nums[i] - unique_nums[i-1]) ==1:
                curr_count+=1
            else:
                curr_count=1
            max_count= max(max_count, curr_count)
        return max_count