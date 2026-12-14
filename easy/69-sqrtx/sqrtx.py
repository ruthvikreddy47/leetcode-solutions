class Solution:
    def mySqrt(self, x: int) -> int:
        left, right = 0, x
        res = x

        while left <= right:
            mid = (left + right) // 2
            
            sqrt = mid * mid
            if sqrt > x:
                right = mid - 1
            else:
                res = mid
                left = mid + 1
        
        return res
        