from collections import defaultdict
class Solution:
    def countPairs(self, nums: list[int], d: int) -> int:
        def d_sum(n):
            sum = 0
            while n > 0:
                sum += n % 10
                n //= 10
            return sum

        diff = [0] * len(nums)
        for i in range(len(nums)):
            diff[i] = d_sum(nums[i])

        count = 0
        freq = defaultdict(int)
        for j in range(d, len(nums)):
            freq[diff[j-d]] += 1
            count += freq[diff[j]]
    
        return count