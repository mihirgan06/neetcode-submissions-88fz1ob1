class Solution:
    def isPalindrome(self, s: str) -> bool:
        '''
            Given: string s return tre if palindrome
            otherwise return false
            palindrome is the same forward and backward

            start a left and right pointer if they ever done equal while iterating htem return false
            we want to clean the string
        '''

        l,r = 0, len(s) - 1


        s = s.strip()
        s = s.lower()


        while l < r:
            if not s[l].isalnum():
                l += 1
                continue
            if not s[r].isalnum():
                r -= 1
                continue
            if s[l] != s[r]:
                return False
            l += 1
            r -= 1
        return True

        