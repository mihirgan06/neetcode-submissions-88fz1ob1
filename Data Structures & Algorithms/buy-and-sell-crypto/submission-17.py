class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        '''
            Given: integer array prices, prices[i] = price of a coin on the ith day
            choose a single day to buy one coin and choose different day to sel in future

            return the max profit you can achieve
            we need to choose a more profitable day int he future
            prices = [10,1,5,6,7,1]

            start l at index 0 corresponding to 10
            move r for a more profitable day
            we didnt find one so move l ie shrink the window
            now we have 1
            we found a profit here
            then we find more profit at 6
            then more profit at 7
            each time update max profit
            keep doing this until we are confident we foumd the max profit

        '''

        l = 0
        max_profit = 0
        for r in range(1, len(prices)):
            #calculate profit if we know it could be profitable
            if prices[r] > prices[l]:
                profit = prices[r] - prices[l]
                max_profit = max(profit, max_profit)
            else:
                l = r
        return max_profit
            
        

        