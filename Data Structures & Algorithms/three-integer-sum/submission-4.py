class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        #sort the array
        nums.sort() #O(nlogn)
        result=[] # new result

        for i in range(len(nums)-2): #fix one position and leave other two for pair 
            
            #duplicate check -1 
            if i>0 and nums[i] == nums[i-1]: #skip using same element to aboid duplicate triplets
                continue

            #two sum with duplicate check

            left=i+1 #starts from the very next position after i (1st pointer)
            right=len(nums)-1  #set at the opposite end

            while left<right: 
                threeSum= nums[i]+nums[left]+nums[right]

                if threeSum>0: #if the sum is greater
                    right-=1 #reduce right as we need to use smaller values. As array is sorted this condition holds true

                elif threeSum<0:
                    left+=1 #we need larger values to get closer to 0

                else:
                    #we found the pair adding upto 0
                    result.append([nums[i],nums[left],nums[right]])

                    #move the pointers to find the next one
                    left+=1
                    right-=1

                    #check if left or right has duplicates, if yes then we skip them
                    #duplicate check - 2
                    while left<right:
                        if nums[left]==nums[left-1]:
                            left+=1 
                        elif nums[right]==nums[right+1]:
                            right-=1
                        else:
                            break

        #total duplicate checks = 3 ; done for each pointer 
        return result