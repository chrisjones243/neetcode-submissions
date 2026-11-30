class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack: List[int] = []

        for token in tokens:
            if token == "+":
                i = stack.pop()
                j = stack.pop()

                stack.append(j + i)
            elif token == "-":
                i = stack.pop()
                j = stack.pop()

                stack.append(j - i)
            elif token == "*":
                i = stack.pop()
                j = stack.pop()

                stack.append(j * i)
            elif token == "/":
                i = stack.pop()
                j = stack.pop()
    
                stack.append(int(float(j) / i))
            else:
                stack.append(int(token))

        return stack[-1]
