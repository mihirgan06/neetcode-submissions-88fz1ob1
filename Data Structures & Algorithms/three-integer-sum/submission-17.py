class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        '''
            Given: nums
            Return triplets [nums[i], nums[j], nums[k]]
            where the three elements add to 0

            we need to sor tthe array
            our goal is O(n^2)
            so sorting the array really doesnt matter


            we need two pointers and an anchor

            we could have multiple triplets but we dont want to have duplicates

            sorting puts the duplicates next to each other

            nums = [-1,0,1,2,-1,-4]
            start an anchor at nums[0] intially
            try the two pointer solution for every nimber using an anchor at nums[0]
            then move the anchor after collecting all valid solutions in a res array


        '''
        nums.sort()
        #start by sorting the array
        res = []
        for i in range(len(nums)):
            anchor = nums[i]
            #handle anchor duplicate logic here
            #check also that i > 0 to avoid index out of bounds error
            l = i + 1
            r = len(nums) - 1
            if i > 0 and anchor == nums[i - 1]:
                continue
            
            
            while l < r:
                three_sum = anchor + nums[l] + nums[r]
                #what if three_sum > result
                if three_sum > 0:
                    r -= 1
                elif three_sum < 0:
                    l += 1
                else:
                    #three_sum == result
                    res.append([anchor, nums[l], nums[r]])
                    l += 1
                    r -= 1
                    while l < r and nums[l] == nums[l - 1]:
                        l += 1
                    while l < r and nums[r] == nums[r + 1]:
                        r -= 1
        return res
                    




        