class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numSet = set(nums)
        ans = 0

        for num in numSet:
            if num - 1 not in numSet:
                count, curr = 0, num
                while curr in numSet:
                    count += 1
                    curr += 1
                ans = max(ans, count)
        
        return ans