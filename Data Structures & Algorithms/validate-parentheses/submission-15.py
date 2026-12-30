class Solution:
    def isValid(self, s: str) -> bool:
        '''
            Given s: consisting of ( ), { }, []
            input s is valid iff every open bracket is closed by same type of close
            open closed in the correct order
            each close has the corresponding open bracket
            s = "[]"

            use a stack push the open [ in the stack
            the first closing bracket should match the top of the stack
            if we push [ onto the stackj tje first close we consider should be ]

            we can checke ach state with booleans



        '''
        stack = []
        for ch in s:
            if ch in "{([":
                stack.append(ch)
            
            else:
            
                if not stack:
                    return False
                val = stack.pop()
                if val == "(" and ch != ")":
                    return False
                elif val == "[" and ch != "]":
                    return False
                elif val == "{" and ch != "}":
                    return False
        return len(stack) == 0
            
        