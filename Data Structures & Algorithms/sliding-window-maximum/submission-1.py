class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        candidates = deque()
        result = []

        for right, value in enumerate(nums):
            left = right - k + 1

            if candidates and candidates[0] < left:
                candidates.popleft()
            
            while candidates and nums[candidates[-1]] <= value:
                candidates.pop()
            
            candidates.append(right)

            if left >= 0:
                result.append(nums[candidates[0]])
        
        return result