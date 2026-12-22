S = []
S.append(10)
S.append(20)
S.append(30)
x = S.pop()
S.append(x + S[-1])
y = S.pop()
S.append(y - S[-1])
print(S)  
