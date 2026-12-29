class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ans = defaultdict(list)
        for i in strs:
            key = [0]*26
            
            for c in i:
                key[ord(c) - ord('a')] += 1
            ans[tuple(key)].append(i)

        return list(ans.values())