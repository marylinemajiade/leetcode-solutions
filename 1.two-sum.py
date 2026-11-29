#
# @lc app=leetcode id=1 lang=python3
#
# [1] Two Sum
#

# @lc code=start
#Brute force solution
#time complexity: O(n^2)
#space complexity: O(1)
class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        for i in range(0, len(nums)):
            for j in range(i+1, len(nums)):
                if nums[i]+nums[j] == target:
                    return [i,j]

#Optimized solution using a dictionary to store the seen numbers and their indices
#time complexity: O(n)
#space complexity: O(n)
class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen = {}

        for i in range(len(nums)):

            # Calculate the complement
            compl = target - nums[i]

            # Check if we have already seen the complement
            if compl in seen:
                return [seen[compl], i]

            # Store the current number and its index
            seen[nums[i]] = i
        
# @lc code=end
