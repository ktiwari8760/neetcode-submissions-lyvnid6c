class Solution:
    def mySqrt(self, x: int) -> int:
        left = 0
        right = x
        possible=-1
        while left <= right:
            mid = (left + right) // 2
            sqr = mid ** 2
            if sqr <= x:
                possible = max(possible , mid)
                left = mid+1
            else:
                right = mid-1
        return possible
