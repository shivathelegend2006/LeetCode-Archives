class Solution:
    def equalSubstring(self, s: str, t: str, maxCost: int) -> int:
        l = 0
        cost = 0
        mx_len = 0

        for r in range(len(s)):
            cost += abs(ord(s[r]) - ord(t[r]) )

            while cost > maxCost:
                cost -= abs(ord(s[l]) - ord(t[l]) )
                l += 1

            mx_len = max(mx_len, r - l +1)

        return mx_len