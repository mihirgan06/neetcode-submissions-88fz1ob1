class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        '''
            2 strings s and t
            return true if the two strings are anagrams
            else return fasle


            anagram --> contain same characters with each character appearing same number of times regardless of order


            same counts hashmap for both
            2 counts hashmaps for s and t respectively
            iterate through one and make sure the other has the same count for the character
        '''
        counts_s = defaultdict(int)
        counts_t = defaultdict(int)
        if len(s) != len(t):
            return False

        #build the two maps
        for ch in s:
            counts_s[ch] += 1
        for ch in t:
            counts_t[ch] += 1

        #iterate through counts_s
        for ch, count in counts_s.items():
            #check if a mismatch
            if counts_s[ch] != counts_t[ch]:
                return False
        return True
        






