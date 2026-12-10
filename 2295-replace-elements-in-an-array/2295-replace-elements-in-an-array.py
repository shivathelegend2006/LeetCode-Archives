from collections import defaultdict
class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        idx = defaultdict(int)
        for i, n in enumerate(nums):
            idx[n] = i

        for x in operations:
            n = x[0]
            i = idx[n]
            nums[idx[n]] = x[1]
            idx[x[1]] = i

        return nums
