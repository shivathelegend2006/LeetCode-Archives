class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        def sign(n):
            return 1 if n >=0 else -1
        nums.sort()
        n1 = nums[0]*nums[-1]
        s1 = sign(n1)
        n2 = nums[0]*nums[1]
        s2 = sign(n2)
        n3 = nums[-2]*nums[-1]
        s3 = sign(n3)
        n = 10**5
        max_n = max(abs(n1), abs(n2), abs(n3))
        return max_n*n