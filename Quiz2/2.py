A = [    [2, 4, 6],    [1, 3, 5],    [7, 9, 11]]
total = 0
for i in range(3):
    for j in range(3): 
       if i == j:
            total += A[i][j]
       elif i + j == 2:
            total -= A[i][j]
print(total)  
