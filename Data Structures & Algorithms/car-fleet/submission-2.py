class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        '''
            n cars traveling to the same destination

            two arrays of integers position and spped, both length n

            position[i] = position of the ith car (miles)
            speed[i] = the speed of the ith car in mph

            destination is position target miles


            Constraints:
            1. a car cannot pass another car ahead of it
                if it reaches the other car it has to drive at the same speed as the car ahead
                alter the speed to match the car ahead

            2. car fleet is a non empty set of cars dribing at same pposition and same speed
            single car also caounts as a fleet

            return the numebr of unique car fleets that will arrive at destinaiton


            target = 10, position = [1,4], speed = [3,2]


            car(1).   car(4)
            -------------------10

            time 1:
            car(1) reaches 4


            car(4) reaches 6

            time 2:
            car(1) reaches 7
            car(4) reaches 8

            time 3:
            car(1) reaches 10
            car(4) reaches 10 --> merge into one car fleet
            return 1

            cars array is a zip of the speed and position for each car

            (position, speed) = [(3,3), (5,2), (7,1)]

            if the two cars intersect we can calculatge the time at which each car will reach the destination

            if the previous car reaches the destination before or at the same time they become a car fleet
            keep the car that comes ahead
            and delete the previous one
            





        '''

        pair = [[p, s] for p, s in zip(position, speed)]
        stack = []
        for p, s in sorted(pair)[:: -1]: #reverse sorted order
            #going through every single car
            #decimal divion
            time = (target - p) / s
            stack.append(time)
            if len(stack) >= 2 and stack[-1] <= stack[-2]:
                #decreasing number of carfleets

                stack.pop()
        return len(stack)



        