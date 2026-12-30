class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        myMap = {}
        for i, num in enumerate(nums):
            myMap[num] = i

        for i in range(len(nums)):
            complement = target - nums[i]
            if complement in myMap and myMap[complement] != i:
                return [i, myMap[complement]]
        return []