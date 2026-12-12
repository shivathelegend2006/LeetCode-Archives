import heapq
class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        m1, m2 = heapq.nlargest(2, (abs(x) for x in nums))
        return m1 * m2 * 10**5
        
        '''
        nums.sort()
        n1 = nums[0]*nums[-1]

        n2 = nums[0]*nums[1]

        n3 = nums[-2]*nums[-1]

        n = 10**5
        max_n = max(abs(n1), abs(n2), abs(n3))
        return max_n*n
        '''