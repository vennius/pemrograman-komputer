queue = []
enqueue = lambda queue, item: queue.append(item)
# dequeue = lambda stack: stack.pop(0)
def dequeue(queue):
    if len(queue) == 0:
        return print("Queue is Empty")

    print("Dequeue: ", queue[0])
    queue.pop(0)


enqueue(queue, "John")
enqueue(queue, "Jane")
enqueue(queue, "Doe")
enqueue(queue, "Stevennius")
enqueue(queue, "Chandra")

print("Sebelum dequeue: ", queue)

dequeue(queue)
dequeue(queue)
dequeue(queue)
dequeue(queue)
dequeue(queue)

print("Setelah dequeue: ", queue)


'''
def is_balanced(text):
    temp_stack = []

    for i in text:
        if i == "(":
            temp_stack.append(i)
        elif i == ")":
            if len(temp_stack) == 0:
                return False
            temp_stack.pop()

    return len(temp_stack) == 0
print(is_balanced("(2x+2)"))
print(is_balanced("(2x+2(50)))"))
'''




'''
hobi_a = {"Basket", "Bernyanyi", "Menari", "Gaming"}
hobi_b = {"Basket", "Bernyanyi", "Badminton", "Lari"}

print(hobi_a.intersection(hobi_b))
print(hobi_a.difference(hobi_b))
'''



