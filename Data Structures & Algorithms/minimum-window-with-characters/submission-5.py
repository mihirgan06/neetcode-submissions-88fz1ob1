class Solution:
    def minWindow(self, s: str, t: str) -> str:
        '''
            given two strings s and t
            return the shortest substring of s such that every character in t including the duplicates is present int he substring
            if not psosible return ""
            s = "OUZODYXAZV", t = "XYZ"

            have and need

            have is what we have from s that matches t
            need is the counts for t

            we need 1 X, 1 Y, 1Z
            as we build a window through the string s
            we check at each step whether have matches need
            once we satisfy the conditon we shrink from the left till we have the smallest substring that satisfies have == need
        '''

        countT = defaultdict(int)
        window = defaultdict(int)
        #build out counts for t
        
        for i in range(len(t)):
            countT[t[i]] += 1
        need = len(countT)
        #count for need
        #count for have starts at 0
        l = 0
        have = 0
        res = ""
        resLen = float("inf")
        for r in range(len(s)):
            #add 1 for the count for the first character of the string s
            window[s[r]] += 1
            if s[r] in countT and window[s[r]] == countT[s[r]]:
                have += 1
            #shrink from the left
            while have == need:
                #if weve found a smaller window update res to be the new window and res len to be the size of the window
                if r - l + 1 < resLen:
                    res = s[l: r + 1]
                    resLen = r - l + 1
                window[s[l]] -= 1
                if s[l] in countT and window[s[l]] < countT[s[l]]:
                    have -= 1
                l += 1
        return res