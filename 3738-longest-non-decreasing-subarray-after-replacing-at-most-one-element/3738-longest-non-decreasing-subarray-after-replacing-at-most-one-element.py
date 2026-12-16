class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        pre = [1]*n
        suf = [1]*n

        for i in range(1,n):
            if nums[i-1] <= nums[i]:
                pre[i] = pre[i-1] + 1
            
        for i in range(n-2,-1,-1):
            if nums[i + 1] >= nums[i]:
                suf[i] = suf[i+1]  + 1

        ans = max(pre)
        for i in range(n):
            p = pre[i-1] if i >0 else 0
            s = suf[i+1] if i < n-1 else 0

            if i > 0 and i < n -1 and nums[i-1] > nums[i+1]:
                ans = max(ans, max(p,s) + 1)
            else:
                ans = max(ans, p + s + 1)
        return ans