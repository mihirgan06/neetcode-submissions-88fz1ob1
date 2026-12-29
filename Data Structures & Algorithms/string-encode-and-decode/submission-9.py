class Solution:
    '''
        algorithm to encode a list of strings to a string

        encoded string sent and decoded back to original list of strings


        length --> delimiter --> string

        because the string could be numbers so we want to have a separation between length and the string

    '''

    def encode(self, strs: List[str]) -> str:
        res = ''
        for string in strs:
            res += str(len(string)) + '#' + string
        return res

    def decode(self, s: str) -> List[str]:
        #iterate through s
        #two pointers two loops
        #move i forward till the delimiter
        res = []
        i = 0
        while i < len(s):
            j = i
            #move i forward till #
            while s[j] != '#':
                j += 1
            #okay i is on the # now
            #we knwo whatever is right before is the length of the string
            length = int(s[i:j])
            #noninclusive so its j to i
            #we now have a distinctive length as an integer
            i = j + 1
            res.append(s[i:i + length])
            i = i + length
        return res
            


            


        
