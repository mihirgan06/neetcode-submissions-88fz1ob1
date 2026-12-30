class Solution:
    def isPalindrome(self, s: str) -> bool:
        '''
            Given: string s return true if palindrome else return false

            palindrome same forward and backward
            1) two pointer approach
            2) check if we have a match everywehre
            3) if we find a mismatch return fasle
            4) alphanum

        '''
        l, r = 0, len(s) - 1
        s = s.lower()
        s = s.strip()
        while l < r:
            if not s[l].isalnum():
                l += 1
                continue
            if not s[r].isalnum():
                r -= 1
                continue
            #the alphanumeroic ;logic also answers s.lower() and s.strip() but adding that isnt a big deal
            if s[l] != s[r]:
                return False
            l += 1
            r -= 1
        return True
            
        