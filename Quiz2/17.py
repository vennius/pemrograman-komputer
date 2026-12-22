def mystery(n):    
    if n <= 1:    
         return 1
    return mystery(n-1) + 2 * mystery(n-2)
 
print(mystery(5))
