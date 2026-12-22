def recursive_sum(A):
    total = 0
    for item in A:
        if isinstance(item, list): 
           total += recursive_sum(item)
        else:
            total += item
    return 


print(recursive_sum(data))  
