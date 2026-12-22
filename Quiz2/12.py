A = [    [[1, 2], [3, 4]],    [[5, 6], [7, 8]],    [[9, 10], [11, 12]]]  
total = 0
for i in range(3):
    for j in range(2):
        total += A[i][j][(i+j) % 2]
print(total)  
