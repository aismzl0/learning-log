

class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        continuous = 0
        result_max = 0
        for current in nums:
            if current == 1:
                continuous += 1
            else:
                continuous = 0
            result_max = max(continuous,result_max)
        return result_max


# 题解
'''class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        maxCount = count = 0

        for num in enumerate(nums):
            if num == 1:
                count += 1
            else:
                maxCount = max(maxCount, count)
                count = 0
        
        maxCount = max(maxCount, count)
        return maxCount
'''