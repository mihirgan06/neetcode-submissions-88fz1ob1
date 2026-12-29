class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        '''
            Given: array of integers nums --> return the length of longest consecutive elements that can be formed
            consecitive sequence --> sequence where each element is exactly 1 greater than previous

            DONT HAVE TO BE CONSECUTIVE INT HE ORIGINAL ARRAY
            convert the entire array into a set
            to check memebership in O(1)


            if num-1 is in the array num isnt the start of the array
            nums = [2,20,4,10,3,4,5]

            2 3 4 5
            --> length of 4


            we want to return the best sequence


        '''
        set_nums = set(nums)
        best_sequence = 0
        
        for num in set_nums:
            if num-1 in set_nums:
                continue
            sequence = 1
            while num + 1 in set_nums:
                sequence += 1
                num += 1
            best_sequence = max(sequence, best_sequence)
        return best_sequence
        


        