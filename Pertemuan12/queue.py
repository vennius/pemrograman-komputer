queue = [1, 2, 3]
enqueue = lambda queue, item: queue.append(item)
dequeue = lambda queue: queue.pop(0)

enqueue(queue, 4)
dequeue(queue)

print(queue)
