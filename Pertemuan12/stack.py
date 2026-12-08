push = lambda stack, data: stack.append(data)
isEmpty = lambda stack: len(stack) == 0

buah = []

# buah.append("Anggur")
push(buah, "Pisang")

buah.pop()
buah.pop()

print(buah)
print(isEmpty(buah))
