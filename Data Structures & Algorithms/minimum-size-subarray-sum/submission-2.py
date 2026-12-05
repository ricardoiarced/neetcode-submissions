class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        left, right = 0, len(nums) - 1
        summ = 0
        length = len(nums) + 1

        for right in range(len(nums)):
            summ += nums[right]

            while summ >= target:
                length = min(length, right - left + 1)
                summ -= nums[left]
                left += 1
        
        return 0 if length > len(nums) else length

