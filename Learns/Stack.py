stack = []

stack.append("A")
stack.append("B")
stack.append("C")

stack.pop()

isEmpty = not bool(stack)

print(stack)
print(stack[-1])
print(isEmpty)
