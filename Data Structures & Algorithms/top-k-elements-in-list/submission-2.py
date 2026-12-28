class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        #is there a way to implement this without sorting, which could reduce
        #the cost to O(n)
        #instead of storing repeating count as value, it can be list positions
        #then it would be instantly picked out to return instead waiting for the sort
        counts = {}
        for n in nums:
            if n in counts:
                counts[n] += 1 #already there
            else:
                counts[n] = 1 #not yet counted
        bucket = [[] for i in range(len(nums) + 1)]
        for n, count in counts.items():
            bucket[count].append(n)
        result = []
        for count in range(len(bucket) -1, 0, -1): #read from the back
            for n in bucket[count]:
                result.append(n) #append all element with this count
                if len(result) == k:
                    return result
        return result
