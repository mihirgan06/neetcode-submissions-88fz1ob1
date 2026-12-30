class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        '''
            Given: integer array piles, piles[i] --> number of bananas in ith pile
            h --> number of hours to eat all bananas

            choose an eating rate of k bananas per hour
            each hour pick on epile and eat k bananas or the entire pule if fewer remain
            wait until the next hour to start another pile
            min integer k such that you can eat all the bananas within h hours
            piles = [1,4,3,2], h = 9

            h = 9 hours to eat all piles
            if k = 4 we can def eat all piles
            the max k can be is the max(piles)
            we know that will work

            piles = [25,10,23,4], h = 4
            k = 1 we know will fail
            k = 25 will def work
            we binary search on k itself

        '''
        l, r = 1, max(piles)

        #we know r works so start res at r
        res = r
        while l <= r:
            k = (l + r) // 2
            hours = 0
            for pile in piles:
                hours += math.ceil(pile / k)
            if hours <= h:
                
                res = min(res, k)
                r = k - 1
            else:
                l = k + 1
        return res

                



        