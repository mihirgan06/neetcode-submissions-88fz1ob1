class Solution:
    def maxArea(self, heights: List[int]) -> int:
        '''
            Given: integer array heights
            heights[i] = height of the ith bar
            chosse two bars to form the sides of a container
            width is the distance between the indices
            height = height of the shorter bar

            the amount of water stored at any point is the area of the box


            the box is the limitation of the min of the two boundary bars * the width

            heights = [1,7,2,5,4,7,3,6]

            start l at 0 and r at 7
            width is the subtraction of the two indices
            and the height is the min of the two bars which is 1
            so wed move the pointer for the shorter of the two bars



        '''
        l, r = 0, len(heights) - 1
        max_water = 0
        while l < r:
            width = r - l
            height = min(heights[l], heights[r])
            area = width * height
            max_water = max(max_water, area)
            if heights[l] < heights[r]:
                l += 1
            elif heights[r] < heights[l]:
                r -= 1
            else:
                l += 1
                r -= 1
        return max_water
                


        