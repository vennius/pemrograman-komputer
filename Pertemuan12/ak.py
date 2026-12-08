playlist = []

enqueue = lambda stack, data: stack.append(data)
dequeue = lambda queue: queue.pop(0)

# ["Flashlight"]
enqueue(playlist, "Flashlight") 

# ["Flashlight", "Stronger"]
enqueue(playlist, "Stronger") 

# ["Flashlight", "Stronger", "Because of You"]
enqueue(playlist, "Because of You") 

# ["Flashlight", "Stronger", "Because of You", "Closer"]
enqueue(playlist, "Closer") 

# ["Flashlight", "Stronger", "Because of You", "Closer", "Bad Day"]
enqueue(playlist, "Bad Day") 

# ["Stronger", "Because of You", "Closer", "Bad Day"]
dequeue(playlist)

# ["Because of You", "Closer", "Bad Day"]
dequeue(playlist)

# ["Closer", "Bad Day"]
dequeue(playlist)

print(playlist)
