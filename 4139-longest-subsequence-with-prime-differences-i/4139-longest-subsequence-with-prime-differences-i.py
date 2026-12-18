import math
class Solution:
    def longestGoodSubsequence(self, nums: list[int]) -> int:

        n = len(nums)
        is_even = n % 2 == 0
        def is_prime(n):
            if n < 2: return False

            for i in range(2, math.isqrt(n)+1):
                if n % i == 0: return False

            return True

        return n // 2 if is_even else n // 2 + 1

