class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        #first calculate product on left hand side
        #[1,2,4,6] -> [1,2,4,6] -> [1,1,2,8]
        result=len(nums)*[0]
        left=1
        for i in range(len(nums)):
            result[i]=left
            left*=nums[i]

        #then calculate on right hand side
        right=1
        for i in range(len(nums)-1,-1,-1):
            result[i]*=right
            right *= nums[i]

        return result

        