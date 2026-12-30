class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        '''
            Given: array of strings tokens representing a vlaid expression in RPN
            [5,2,-] --> 5 - 2
            return the value of the expression
            +, -, *, /
            / truncates towards 0 so use //

            we wanna push the actual numbers and do the actual computation after popping the two values
            repush the value of the expression onto the stack
            the top of stack can be the final result
            tokens = ["1","2","+","3","*","4","-"]

            push 1 and 2 
            then pop 1 and 2 since we hit a + solve 2 + 1 then push
            now the top of the stack is 3
            pusgh 3 on the stack
            then push 9 on the stack from multiplcation
            then push 4
            9 - 4
            sp val2 comes first





        '''
        stack = []
        for token in tokens:
            if token not in "+-*/":
                stack.append(token)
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
                stack.append(val2 * val1)
            else:
                val1 = int(stack.pop())
                val2 = int(stack.pop())
                stack.append(int(val2 / val1))
        return int(stack[-1])
            

