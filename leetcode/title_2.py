"""
给定一个字符串 s ，请你找出其中不含有重复字符的最长子串的长度。
示例 1:
输入: 
s = "abcabcbb"
输出: 3 
再做一次"""


class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        occ = set()
        n = len(s)
        rk, ans = -1, 0
        for i in range(n):
            if i != 0:
                occ.remove(s[i - 1])
            while rk + 1 < n and s[rk + 1] not in occ:
                occ.add(s[rk + 1])
                rk += 1
            ans = max(ans, rk - i + 1)
        return ans

