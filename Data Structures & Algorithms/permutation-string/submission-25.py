class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        '''
            Given: 2 strings s1 and s2
            true --> s2 contains a permutation of s1
            false otherwise
            s1 = "abc", s2 = "lecabee"

            cab is the permutation here

            s1 = "abc", s2 = "lecaabee"
            no permutation in a row
            counts for s1 
            iterate iwth a fixed window
            but we have repeated work if we want to create the hashmap everytime

            1) compute counts for s1
            2) check if we hit that in the first window
            3) then mvoe through the rest of the s2
            4) outgoing and incoming character
            



        '''
        counts_s1 = defaultdict(int)
        for ch in s1:
            counts_s1[ch] += 1
        #now counts_s1 has counts for each charcter in s1
        k = len(s1)
        counts_s2 = defaultdict(int)
        for ch in s2[0:k]:
            counts_s2[ch] += 1
        if counts_s2 == counts_s1:
            return True
        l = 0
        for r in range(k, len(s2)):
            counts_s2[s2[r]] += 1
            outgoing = s2[r - k]
            counts_s2[outgoing] -= 1
            if counts_s2[outgoing] == 0:
                del counts_s2[outgoing] 
            if counts_s2 == counts_s1:
                return True
        return False





