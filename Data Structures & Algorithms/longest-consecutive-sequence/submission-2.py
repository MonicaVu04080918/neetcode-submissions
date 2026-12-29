class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        s = set(nums)
        count = 0
        for n in s:
            if n - 1 not in s: #identify the start of the sequence if value before it is not in set
                length = 1
                while n + length in s:
                    length += 1
                count = max(count, length)
        return count