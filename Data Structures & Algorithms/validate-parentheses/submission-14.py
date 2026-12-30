class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        closeDict = {')': '(', ']': '[', '}': '{'}
        for i in s:
            if i in "({[":
                stack.append(i)
            else:
                if not stack:
                    return False
                elif closeDict[i] != stack[-1]:
                    return False
                else:
                    stack.pop()

        return not stack