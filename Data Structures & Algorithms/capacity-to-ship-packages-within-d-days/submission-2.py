class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        left, right = max(weights), sum(weights)
        res = right

        def can_ship(cap):
            ships, curr_cap = 1, cap

            for w in weights:
                if curr_cap - w < 0:
                    ships += 1
                    if ships > days:
                        return False
                    curr_cap = cap
                curr_cap -= w
            return True

        while left <= right:
            cap = (left + right) // 2

            if can_ship(cap):
                res = min(res, cap)
                right = cap - 1
            else:
                left = cap + 1
        
        return res