class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        #traverse through the strs
        #add the word itself a value(list), and the letters as the key of a dict
        #if any other words have the similar letters or key, then add the word as the next ele of the list
        groups = {}
        for word in strs:
            key = "".join(sorted(word))
            if key not in groups:
                groups[key] = []
            groups[key].append(word)
        return list(groups.values())