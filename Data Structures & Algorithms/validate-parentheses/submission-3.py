class Solution:
    def isValid(self, s: str) -> bool:
        parenthesis = {'(' : ')', '{' : '}', '[' : ']'}
        stack = []
        for i in s:
            if i in parenthesis:
                stack.append(i)
            else:
                if len(stack)==0 or parenthesis[stack[-1]]!=i:
                    return False
                
                stack.pop()

        if len(stack)==0:
            return True
        else:
            return False