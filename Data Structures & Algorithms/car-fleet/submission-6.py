class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        '''
            n cars traveling to same destination

            position[i] = position of the ith car
            spped[i] = speed of the ith car

            destination --> position target miles
            target = 10, position = [1,4], speed = [3,2]
            car fleet is a non-empty set of cars trabveling at same position and same speed


            we want t compare time objects
            time = (dest - position)/ speed
            target = 10, position = [1,4], speed = [3,2]
            we want to process from the cars closest to the destination

        '''
        pair = [[p, s] for p, s in zip(position, speed)]
        stack = []
        for position, speed in sorted(pair)[::-1]:
            time = (target - position) / speed
            stack.append(time)
            #calculate time and append to the stack for each car starting from the right
            if len(stack) >= 2 and stack[-1] <= stack[-2]:
                stack.pop()
        return len(stack)