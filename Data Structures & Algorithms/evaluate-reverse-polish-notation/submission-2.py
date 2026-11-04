class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for token in tokens:
            if token == "+" or token == "-" or token == "*" or token == "/":
                num1 = int(stack.pop())
                num2 = int(stack.pop())
                if token == "+":
                    stack.append(num1 + num2)
                if token == "*":
                    stack.append(num1 * num2)
                if token == "-":
                    stack.append(num2 - num1)
                if token == "/":
                    stack.append(num2 / num1)
            else:
                stack.append(token)
        return int(stack[0])