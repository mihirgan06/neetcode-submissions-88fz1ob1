from collections import defaultdict
class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        '''
            Given string s with only uppercase English cahracters and k
            you can choose up to k characters and replace with any other uppercase english character

            after performing at most k replacements return length of longest substring with oly one distinct character
            s = "XYYX", k = 2

            4
            replace either the X or the Y
            or the Ys with Xs
            s = "AAABABB", k = 1
            we wanna replace that one B

            1) keep expanding a variable sliding window
            2) "AAABABB" index 3 is what we want to replace
            max window can represnet the largeest substring
            r - l + 1
            3) counter hashmap 
            4) num_replacements <= k
            5) maxfreq --> max count letter in the window
            6) shrink window while num_replacemnts exceeds k




        '''
        max_window = 0
        counts = defaultdict(int)
        max_freq = 0
        l = 0
        r = 0
        while r < len(s):

            counts[s[r]] += 1
            max_freq = max(max_freq, counts[s[r]])
            #find which cahracter appears the most in the window
            #the number of replacments is the size of the window - the max freq character int hat window
            num_replacements = (r - l + 1) - max_freq
            while num_replacements > k:
                counts[s[l]] -= 1
                l += 1
                num_replacements = (r - l + 1) - max_freq
            max_window = max(r - l + 1, max_window)
            r += 1
        return max_window
        