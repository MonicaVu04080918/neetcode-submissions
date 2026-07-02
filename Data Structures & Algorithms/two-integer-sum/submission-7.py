class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # for i in range (len(nums)):
        #     for j in range (i+1, len(nums)):
        #         if nums[i] + nums[j] == target:
        #             return [i, j]
        # return []
        arr = []
        for i, num in enumerate(nums):
            arr.append([num, i])
        #sort
        arr.sort()
        #two pointer
        i, j = 0, len(nums) - 1
        while i < j:
            if arr[i][0] + arr[j][0] > target:
                j -= 1
            elif arr[i][0] + arr[j][0] < target:
                i += 1
            else:
                return [min(arr[i][1], arr[j][1]),
                        max(arr[i][1], arr[j][1])]

                