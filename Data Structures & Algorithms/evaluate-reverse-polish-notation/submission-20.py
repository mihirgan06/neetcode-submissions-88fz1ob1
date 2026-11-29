class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        '''
            given: array of strings tokens that represnets a valid arithmetic expression in RPN

            operand comes after operator

            tokens = ["1","2","+","3","*","4","-"]

            ((1 + 2) * 3) - 4


            push 1 and 2 onto the stack

            then we encounter addition
            pop twice from the stack and compute that valie
            push that value onto the stack
            now the top of the stack is 3
            then we encounter 3
            push it ontp the stack
            we encounter *
            compute the multiplcation and push it back onto stack
            now the top of the stack is 9
            we encounter 4
            push 4
            we want to do val2 - val1





        '''

        stack = []
        for token in tokens:
            if token not in "+-*/":
                stack.append(token)
            #case 1: addition
            elif token == "+":
                val1 = int(stack.pop())
                val2 = int(stack.pop())
                stack.append(val2 + val1)
            elif token == "-":
                val1 = int(stack.pop())
                val2 = int(stack.pop())
                stack.append(val2 - val1)
            elif token == "*":
                val1 = int(stack.pop())
                val2 = int(stack.pop())
                stack.append(int((val2 * val1)))
            elif token == "/":
                val1 = int(stack.pop())
                val2 = int(stack.pop())
                stack.append(int(val2 / val1))
        return int(stack[-1])