x = [2, 5, 9, 1, 0, -1, -19, 22, 109]

x.append(23)
x.append(100)
minimum = x[0]

for i in x:
    if i < minimum:
        minimum = i

print(minimum)

print("x: ", x)
