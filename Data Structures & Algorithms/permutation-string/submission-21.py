class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        '''
            given: two strings s1 and s2
            return true if s2 contains a permutation of s1
            false otherwise
            this means permutation of s1 exists as a substring of s2
            then return true
            permutation is same letters and same counts potentially different order


            s1 = abc
            s2 = lecabee
            a --> 1
            b --> 1
            c --> 1

            counts for s1
            move through s2 accounting for fixed window size
            check for a window where these counts match
            return true when we find a match else false if we iterate through without a match

        '''
        counts_s1 = defaultdict(int)
        for ch in s1:
            counts_s1[ch] += 1
        #now counts_s1 has counts for each character in s1

        for r in range(len(s2) - len(s1) + 1):
            counts_s2 = defaultdict(int)
            for i in range(r, r + len(s1)):
                counts_s2[s2[i]] += 1
            if counts_s2 == counts_s1:
                return True
        return False



        