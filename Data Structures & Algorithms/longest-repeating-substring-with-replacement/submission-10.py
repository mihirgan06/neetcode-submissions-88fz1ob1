class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        '''
            Given: string s with only uppercase english characters

            and integer k

            choose up to k characters of the string and replace then with any other uppercase english cahracter
            after performing at most k replacement return the length of the longest substring with only one distinct character


            use a counts hashmap

            s = "XYYX", k = 2

            iterate through buuld up the counts hashmap

            X --> 2
            Y --> 2
            we can perform 2 replacements
            so either replace X or Y


            s = "AAABABB", k = 1

            A --> 4
            B --> 3
            we would want to replace one B
            but we wont know the placements of the characters without a sliding window


            Updated approach:
            use a variable sliding window
            compute counts WHILE moving the window
            replace the characters with lesser counts that increase the max length
        '''

        l = 0
        counts = defaultdict(int)
        num_replacements = 0
        max_freq = 0
        max_window = 0

        for r in range(len(s)):
            counts[s[r]] += 1
            #update the max)freq
            max_freq = max(counts[s[r]], max_freq)
            #the number of replacemnts is the window size - max_freq
            replacements_needed = (r - l + 1) - max_freq
            while replacements_needed > k:
                #shrink the window till the replacements needed matches k
                counts[s[l]] -= 1
                l += 1
                replacements_needed = (r - l + 1) - max_freq
            max_window = max(r - l + 1, max_window)
            
        return max_window
        


            


        