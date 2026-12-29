class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ans = []
        dict = {}
        for i in strs:
            s = tuple(sorted(i))
            if s in dict:
                dict[s].append(i)
            else:
                dict[s] = [i]
        
        for key in dict:
            ans.append(list(dict.get(key)))

        return ans