class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        pre_sum = 0
        result = []

        for num in nums:
            pre_sum += num
            result.append(pre_sum)
        
        return result

        