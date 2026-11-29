class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        '''
            Given: integer array piles
            piles[i] = numebr of bananas in the ith pile
            also given integer h
            number of hours you have to eat all the bananas
            

            k = bananas per hour such that you can eat all the bananas in h hours

            each hour you may choose a pile of banans
            and eat k banans from that piule
            if the pule has less than k bannas finish that pile but cant start form another pile till next hour


            the trick is we binary search on k to find the optimal k such that we can find the min k
            piles = [25,10,23,4], h = 4

            if k = 25
            we eat 25 bananas in one slot
            then 10 then 23 then 4

            this is the max k can be is max(piles)
            it is essentially guaranteed to work when k = the max piles
            so we want to see if we can do better

            piles = [1,4,3,2], h = 9

            k = 4

            easily finish within 9 hours
            least we can do is 1

            start res at max piles since we knwo that works 
            hold an hpours variable starting at 0 and then add to it the hours needed to complete piles in 

        '''
        l, r = 1, max(piles)
        res = r


        while l <= r:
            k = (l + r) // 2
            hours = 0
            for pile in piles:
                hours += math.ceil(pile/ k)
            if hours <= h:
                res = min(k, res)
                r = k - 1
            else:
                # we need a higher k to finish
                l = k + 1
        return res
            
        