class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        f = [nums[0]]
        b = [sum(nums)]
        n = len(nums)

        for i in range(1,n):
            f.append(f[i-1] + nums[i])
            b.append(b[i-1] - nums[i-1])
        b.pop(0)
        b.append(0)
        mi = 0
        md  = float('inf')
        for i in range(0,n-1):
            a = f[i]//(i+1)
            c = b[i]//(n-i-1)
            diff = abs(a-c)
            if diff < md:
                md = diff
                mi = i
        if f[n-1]//n < md:
            mi = n-1
        return mi