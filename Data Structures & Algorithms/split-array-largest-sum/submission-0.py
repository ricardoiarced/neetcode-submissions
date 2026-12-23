class Solution:
    def splitArray(self, nums: List[int], k: int) -> int:
        def fits(cap: int) -> bool:
            parts = 1
            current_sum = 0
            for value in nums:
                if current_sum + value > cap:
                    parts += 1
                    if parts > k:
                        return False
                    current_sum = value
                else:
                    current_sum += value
            return True
        
        left, right = max(nums), sum(nums)
        while left < right:
            mid = left + (right - left) // 2
            if fits(mid):
                right = mid
            else:
                left = mid + 1
        return left