class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        l = [2]*n
        r = [2]*n
        l[0] = 1
        r[n-1] = 1

        for i in range(2,n):
            if nums[i] - nums[i-1] == nums[i-1] - nums[i-2]:
                l[i] = l[i-1] +1

        for i in range(n-3,-1,-1):
            if nums[i+1] - nums[i] == nums[i+2] - nums[i+1]:
                r[i] = r[i+1] +1

        ans = max(l)

        for i in range(n):

            if i>0: ans = max(ans, l[i-1] + 1)  
            if i < n-1: ans = max(ans, r[i+1] + 1)

            if 0 < i < n-1 and(nums[i+1] - nums[i-1] ) % 2 == 0:
                gap = (nums[i+1] - nums[i-1]) // 2
                length = 3
                if i >= 2 and nums[i - 1] - nums[i - 2] == gap:
                    length += l[i - 1] - 1
                if i <= n - 3 and nums[i + 2] - nums[i + 1] == gap:
                    length += r[i + 1] - 1

                ans = max(ans, length)
        return ans