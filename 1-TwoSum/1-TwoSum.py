# Last updated: 12/22/2026, 3:20:35 AM
1class Solution:
2    def twoSum(self, nums: list[int], target: int) -> list[int]:
3        prevMap = {} # val : index 
4
5        for i , n in enumerate(nums):
6            diff = target - n 
7            if diff in prevMap: 
8                return [prevMap[diff], i]
9            prevMap[n] = i
10        
11        return