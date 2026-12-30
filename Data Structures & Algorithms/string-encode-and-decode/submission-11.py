class Solution:
    '''
        Algorithm:
        - convert a list of strings to a string

        the string can have a number right

        so we need a delimiter separating the length of the string from the actual string itself\

        how to rebuild the lsit
        start with an empty list
        "5#Hello5#World"
        two pointers i and j
        move j till it hits 3
        save the length as 5
        j is at #
        move i to j + 1
        i points to the H
        i:i+5
        move i to i + length before the next iteration





    '''

    def encode(self, strs: List[str]) -> str:
        res = ''
        for word in strs:
            res += str(len(word)) + '#' + word
        #build a res string
        return res


    def decode(self, s: str) -> List[str]:
        res = []
        i = 0

        while i < len(s):
            j= i
            while s[j] != '#':
                j += 1
            #atp s[j] = #
            length = int(s[i:j])
            #the length of the string is everything we have before j
            i = j + 1
            res.append(s[i:i + length])
            #append the word itself
            i = i + length

        return res





        


