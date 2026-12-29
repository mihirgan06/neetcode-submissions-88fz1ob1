class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        '''
            given an array of strings strs
            group all anagrams together into sublists


            we want to return a list of lists


            anagram --> same charaters as another string
            so each string would have the same coutns to be an anagram we ned to grouop these
            we could sort
            ORRRR
            we could do a seperate count for each in the form of an alphabet
            and then have the key be the alphabet 
            alphabet would be [0] *26 
            subtract ord(a) frome ach cahracter at the cahracter level 
            map at the word level
        '''

        #map to a list
        counts = defaultdict(list)

        for word in strs:
            alpha = [0] * 26
            for ch in word:
                alpha[ord(ch) - ord('a')] += 1
            counts[tuple(alpha)].append(word)
        return list(counts.values())
                



        