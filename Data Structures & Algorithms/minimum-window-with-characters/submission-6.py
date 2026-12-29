class Solution:
    def minWindow(self, s: str, t: str) -> str:
        '''
            Given: two strings s and t, return the shortest substring of s such that every character in t including duplicates is present int he substring
            return the shortest substring of s such that every character in t including duplicates is present int he substring
            if such a substring does nto exist return empty string ""
            
            s = "OUZODYXAZV", t = "XYZ"

            seeking X --> 1, Y --> 1, Z --> 1
            this is what we need

            Brute Force:
            S = "ADOBECODEBANC" t = ABC
            2 hashmaps
            1. Counts of t
                we need at least 1 A, 1 B, 1 C
                find the minimum substring satisfying this condition
            2. if we dont have what we need we need ot expand our window
            3. keep expanding till we have what we need
            Repeated work is checking each part of the hashmap for have >= need
            result is the size of the window which is 6 initially

            Linear solution:
            S = "ADOBECODEBANC" t = ABC
            with t = ABC --> need = 3
            have can become 1 because we have an A
            now we only compare the character we add and the have andc need 
            now we want a smaller reuslt
            remove A so now have becomes 2
            and A gets to 0 in the have
            not valid anymore so keep expanding to the right

            
            

        '''
        if t == "":
            return ""
        countT, window = {}, {}
        for c in t:
            countT[c] = 1 + countT.get(c, 0)
        have, need = 0, len(countT)
        res, resLen = [-1, -1], float('inf')
        l = 0
        #iterate through every character in s
        for r in range(len(s)):
            c = s[r]
            window[c] = 1 + window.get(c, 0)

            #does this count satisfy
            if c in countT and window[c] == countT[c]:
                #increment have if we have a mathcing cahracter
                have += 1
            #if we met the condition
            while have == need:
                #update the result
                if (r - l + 1) < resLen:
                    res = [l, r]
                    resLen = (r- l + 1)
                #keep shrinking from the left
                #pop from the left
                window[s[l]] -= 1
                if s[l] in countT and window[s[l]] < countT[s[l]]:
                    have -= 1

                l += 1
        l, r = res
        return s[l: r + 1] if resLen != float('inf') else ""
