class Solution:
    def getAverages(self, nums: list[int], k: int) -> list[int]:
        n = len(nums)
        if k == 0: return nums
        if 2*k  + 1> n:
            return [-1]*n


        res = [-1]*n
        ws = 2*k + 1
        w_sum = sum(nums[:ws])
        res[k] = w_sum // ws

        for i in range(k+1, n-k):
            w_sum += nums[i+k] - nums[i-k-1]
            res[i] = w_sum // ws

        return res
        
        