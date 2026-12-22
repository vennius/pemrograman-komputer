A = [3, 6, 9, 12, 15, 18]
for i in range(len(A)-1):
     A[i] = A[i] + A[i+1]
 
A.pop(2)
A.insert(1, A[-1])
print(A) 
