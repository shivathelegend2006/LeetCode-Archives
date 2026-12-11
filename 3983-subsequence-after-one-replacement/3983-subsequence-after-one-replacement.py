class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n,m= len(s), len(t)
        if n > m: return False

        pref = [m] * n
        j = 0
        for i in range(n):
            while j < m and t[j] != s[i]:
                j += 1
            if j == m:
                break
            pref[i] = j
            j += 1

        suff = [-1] * n
        j = m - 1
        for i in range(n - 1,-1 ,-1):
            while j >= 0 and t[j] != s[i]:
                j -= 1

            if j < 0 : break
            suff[i] = j
            j -= 1

        for k in range(n):
            left = pref[k-1] if k >0 else -1
            right = suff[k+1] if k < n-1 else m
            if left + 1 < right:
                return True

        return False 