class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        #the below is cleaner code, the orginal code is below the current one
        n = len(nums)
        total = sum(nums)
        ls = 0 #left sum
        best_idx = 0
        min_diff = float('inf')

        for i, num in enumerate(nums):
            ls += num
            rs = total - ls #right sum
            la = ls // (i+1)
            ra = rs // (n - i - 1) if i < n - 1 else 0

            diff = abs(la - ra)
            if diff < min_diff:
                min_diff = diff
                best_idx = i
        return best_idx


        '''
        below is the orginal code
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
        '''