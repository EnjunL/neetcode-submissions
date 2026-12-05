class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack=[]
        for op in tokens:
            if op == '+':
                a=stack.pop()
                b=stack.pop()
                b=a+b
                stack.append(b)
            elif op == '-':
                a=stack.pop()
                b=stack.pop()
                b = b-a
                stack.append(b)
            elif op == '*':
                a=stack.pop()
                b=stack.pop()
                b=b*a
                stack.append(b)
            elif op == '/':
                a=stack.pop()
                b=stack.pop()
                b=int(b/a)
                stack.append(b)          
            else:
                stack.append(int(op))
        return stack[-1]
