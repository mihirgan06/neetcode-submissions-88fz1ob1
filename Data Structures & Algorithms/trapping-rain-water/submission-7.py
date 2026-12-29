class Solution:
    def trap(self, height: List[int]) -> int:
        '''
            Given: array of non-negative integers height
            representing an elevation map
            each value height[i] represents the height of bar
            widht of 1
            return the total amount of water that cna be trapped btwn bars
            height = [0,2,0,3,1,0,1,3,2,1]
            at index 0 --> 0 water can be trapped because no left boudnary

            index 2 --> 2 cells can be trapped 
            the height here is capped by the min of the neighboring walls
            the water trapped above a bar can be the min of the two max boundary bars - the value at that cell
            let me give an example

            the min of the two bondary bars at the start is 0 and 1
            so 0 - 0 so we can store 0 water at cell 1
            the shorter of two bars is the pointer we move
            now the left pointer points to 2
            the min is 1 - 2 is - 1 we cant store negative water so move the right pointer 
            2 <= 2 sdo just move 2 
            now keft pooints to 0 so we can trap 2 wafter cells there
            mvoe l
        '''
        trapped_water = 0
        l, r = 0, len(height) - 1
        maxL = height[l]
        maxR = height[r]
        while l < r:
            if maxL <= maxR:
                l += 1
                maxL = max(height[l], maxL)
                trapped_water += maxL - height[l]
            elif maxL > maxR:
                r -= 1
                maxR = max(height[r], maxR)
                trapped_water += maxR - height[r]
        return trapped_water
            
                
        