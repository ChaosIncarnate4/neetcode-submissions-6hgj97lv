class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        operands = "+-*/"
        stack = []

        for i in tokens:
            if i in operands:
                b = int(stack.pop())
                a = int(stack.pop())
                if i == '+':
                    stack.append(a + b)
                elif i == '-':
                    stack.append(a - b)
                elif i == '*':
                    stack.append(a * b)
                elif i == '/':
                    stack.append(int(a / b))
            else:
                stack.append(int(i))

        return stack[-1]