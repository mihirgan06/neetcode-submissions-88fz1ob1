class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        '''
            Given: string s
            Find the length of longest substrign without duplicate characters
            s = "zxyzxyz"
            hold a set
            start l at 0
            move r forward until we encounter another z

            



        '''
        max_length = 0
        l = 0
        seen = set()
        if len(s) == 0:
            return 0

        for r in range(len(s)):
            while s[r] in seen:
                seen.remove(s[l])
                l += 1

            seen.add(s[r])
            max_length = max(len(seen), max_length)
        return max_length