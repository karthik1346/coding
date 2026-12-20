class Solution(object):
    def twoSum(self, nums, target):
        l=0
        r=len(nums)-1

        while l<r:
            sum=nums[l]+nums[r]

            if sum==target:
                return [l+1,r+1]
            
            elif sum<target:
                l+=1
            else:
                r-=1