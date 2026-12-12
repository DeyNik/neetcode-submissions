class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort() #O(nlogn)
        res=[]
        
        #set one element and use two sum for the next two
        for i in range(len(nums)-2):
            
            if i>0 and nums[i]==nums[i-1]:
                continue #skip duplicate first element to avoid duplicate triplets

            left = i+1
            right = len(nums)-1 #skip remaining two numbers

            #two sum on sorted array
            while left< right:
                total = nums[i]+nums[left]+nums[right]

                if total <0:
                    left+=1 #sum is small, increase left
                elif total >0:
                    right-=1 #sum is large , decrease right

                else:
                    res.append([nums[i], nums[left], nums[right]]) #solution is found
                    #keep incrementing to check next set
                    left+=1
                    right-=1

                    while left<right and nums[left]==nums[left-1]:
                        left+=1 #skip duplicate left value

                    while left<right and nums[right]==nums[right+1]:
                        right -=1 #skip duplicate right value

        return res