class Solution:
    def mySqrt(self, x: int) -> int:
        left, right = 0, x

        while left <= right:
            mid = left + (right - left) // 2
            candidate = mid * mid

            if candidate > x:
                right = mid - 1
            elif candidate < x:
                left = mid + 1
            else:
                return mid
        return right