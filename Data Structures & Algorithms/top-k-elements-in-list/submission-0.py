class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = {}
        for n in nums:
            if n in counts:
                counts[n] += 1 #already there
            else:
                counts[n] = 1 #not yet counted
        fre_ele = sorted(counts, key=counts.get, reverse = True)
        return fre_ele[:k]
