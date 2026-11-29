class Solution:
    '''
        Design an alg to encode a list of strings to a string
        encoded string is then decoded to original list

        Encode:
        * res string
        for each string append the length of the string followed by delimiter then the string itself


        Decode:
        2 pointer approach
        have 

    '''

    def encode(self, strs: List[str]) -> str:
        res = ""
        for string in strs:
            res += str(len(string)) + "#" + string
        return res


    def decode(self, s: str) -> List[str]:
        res = []
        i = 0

        while i < len(s):
            j = i
            #start j at i
            #move j forward to where the length of the string is
            while s[j] != "#":
                j += 1
            #now s[i:j] is the length of the string
            length = int(s[i:j])
            i = j + 1
            #i now points to the start of the string
            word = s[i: i + length]
            res.append(word)
            i = i + length
        return res
            

            

        
