class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        nums.sort();
        status = False
        for i in range (len(nums)):
            if (i < (len(nums)-1)) and (nums[i] == nums[i+1]):
                status = True
                #return status    
        return status